"""Stage33 HTTPS transport + durable recipient for homologation/staging.

The recipient persists delivery by idempotency key, signs responses, and
rejects nonce replay and conflicting retransmission. Production still needs
external IAM, rate limits, KMS and a separately hosted destination.
"""
from __future__ import annotations
from contextlib import closing
import hashlib
import hmac
import http.client
import json
import math
import os
import secrets
import sqlite3
import ssl
import time
from urllib.parse import urlsplit

from stage33_verified_receipts import FIELDS, canonical, sign_receipt, VerifiedReceiptStore

REQ_FIELDS = frozenset({'audience','delivery_key','destination','issued_at','key_id','nonce',
                        'payload_sha256','tenant','realm','operation_id','verb'})
MAX_BYTES = 131072

class RemoteTransportError(RuntimeError):
    pass


def _req_mac(request: dict,secret: bytes)->str:
    return hmac.new(secret,b'SKILLS-MARKET-REQUEST-V1\0'+canonical(request),hashlib.sha256).hexdigest()


def signed_request(request: dict,secret: bytes)->dict:
    if not isinstance(request,dict) or set(request) not in (REQ_FIELDS, REQ_FIELDS|{'payload'}):
        raise ValueError('request shape invalid')
    return {**request,'request_hmac':_req_mac(request,secret)}


class DurableRecipient:
    def __init__(self,path: str,secrets_by_key: dict,*,audience:str,destination:str):
        if not audience or not destination or not secrets_by_key:
            raise ValueError('recipient identity and provisioned keys required')
        self.path,self.secrets,self.audience,self.destination=path,secrets_by_key,audience,destination
        self.allowed_tenants={}
        for key,val in self.secrets.items():
            if (not isinstance(key,str) or not isinstance(val,tuple) or len(val)!=2
                or not isinstance(val[0],str) or not val[0]
                or not isinstance(val[1],bytes) or len(val[1])<32):
                raise ValueError('recipient key must be pinned to tenant and secret')
            self.allowed_tenants[key]=val[0]
            self.secrets[key]=val[1]
        with closing(sqlite3.connect(path,timeout=5)) as db:
            db.execute('PRAGMA busy_timeout=5000')
            db.execute('''CREATE TABLE IF NOT EXISTS received_deliveries
              (delivery_key TEXT PRIMARY KEY NOT NULL, tenant TEXT NOT NULL,
               realm TEXT NOT NULL, operation_id TEXT NOT NULL,
               payload_sha256 TEXT NOT NULL, payload TEXT NOT NULL,
               receipt TEXT NOT NULL, created_at INTEGER NOT NULL)''')
            db.execute('''CREATE TABLE IF NOT EXISTS received_request_nonces
              (key_id TEXT NOT NULL, nonce TEXT NOT NULL, created_at INTEGER NOT NULL,
               PRIMARY KEY(key_id,nonce))''')
            db.commit()

    def handle(self,request:dict, *, now=None)->dict:
        now = int(time.time()) if now is None else now
        if not isinstance(request,dict) or set(request) not in (REQ_FIELDS|{'request_hmac'}, REQ_FIELDS|{'payload','request_hmac'}):
            raise PermissionError('invalid request')
        unsigned={key:request[key] for key in request if key!='request_hmac'}
        kid=unsigned['key_id']
        if type(kid) is not str or kid not in self.secrets:
            raise PermissionError('unknown key')
        if (unsigned['destination']!=self.destination or unsigned['audience']!=self.audience
            or type(unsigned['issued_at']) is not int or abs(now-unsigned['issued_at']) > 60
            or type(unsigned['nonce']) is not str or not 16<=len(unsigned['nonce'])<=128
            or type(unsigned['tenant']) is not str or not 1<=len(unsigned['tenant'])<=128
            or type(unsigned['realm']) is not str or not 1<=len(unsigned['realm'])<=128
            or type(unsigned['operation_id']) is not str or not 1<=len(unsigned['operation_id'])<=128
            or type(unsigned['delivery_key']) is not str or not 1<=len(unsigned['delivery_key'])<=128
            or type(unsigned['payload_sha256']) is not str or len(unsigned['payload_sha256'])!=64
            or any(c not in '0123456789abcdef' for c in unsigned['payload_sha256'])
            or unsigned['verb'] not in ('deliver','lookup')
            or unsigned['tenant'] != self.allowed_tenants[kid]):
            raise PermissionError('invalid identity')
        mac=request['request_hmac']
        if type(mac) is not str or len(mac)!=64 or not hmac.compare_digest(mac,_req_mac(unsigned,self.secrets[kid])):
            raise PermissionError('invalid request authentication')
        with closing(sqlite3.connect(self.path,timeout=5)) as db:
            db.execute('PRAGMA busy_timeout=5000')
            db.execute('BEGIN IMMEDIATE')
            try:
                db.execute('INSERT INTO received_request_nonces VALUES (?,?,?)',(kid,unsigned['nonce'],now))
                if unsigned['verb']=='deliver':
                    payload=unsigned.get('payload')
                    if type(payload) is not str or len(payload.encode('utf-8'))>MAX_BYTES or hashlib.sha256(payload.encode()).hexdigest()!=unsigned['payload_sha256']:
                        raise PermissionError('payload mismatch')
                    old=db.execute('SELECT tenant,realm,operation_id,payload_sha256,receipt FROM received_deliveries WHERE delivery_key=?',
                                   (unsigned['delivery_key'],)).fetchone()
                    if old:
                        if old[:4] != (unsigned['tenant'],unsigned['realm'],unsigned['operation_id'],unsigned['payload_sha256']):
                            raise PermissionError('idempotency collision')
                        receipt=old[4]
                    else:
                        receipt='delivery:'+secrets.token_hex(16)
                        db.execute('INSERT INTO received_deliveries VALUES (?,?,?,?,?,?,?,?)',
                                   (unsigned['delivery_key'],unsigned['tenant'],unsigned['realm'],unsigned['operation_id'],
                                    unsigned['payload_sha256'],payload,receipt,now))
                else:
                    if 'payload' in unsigned:
                        raise PermissionError('lookup may not send payload')
                    row=db.execute('SELECT tenant,realm,operation_id,payload_sha256,receipt FROM received_deliveries WHERE delivery_key=?',
                                   (unsigned['delivery_key'],)).fetchone()
                    if row and row[:4]!=(unsigned['tenant'],unsigned['realm'],unsigned['operation_id'],unsigned['payload_sha256']):
                        raise PermissionError('identity mismatch on lookup')
                    receipt=row[4] if row else None
                db.execute('COMMIT')
            except BaseException:
                db.execute('ROLLBACK')
                raise
        return sign_receipt({'audience':self.audience,'delivery_key':unsigned['delivery_key'],
                     'destination':self.destination,'issued_at':now,'key_id':kid,
                     'nonce':unsigned['nonce'],'payload_sha256':unsigned['payload_sha256'],
                     'receipt':receipt or '', 'status':'DELIVERED' if receipt else 'UNKNOWN'},self.secrets[kid])


class TLSRecipientClient:
    """Pinned HTTPS, no redirect, bounded body and explicit fail-closed result."""
    def __init__(self, *, endpoint:str,allowed_host:str,ca_file:str,store:VerifiedReceiptStore,
                 receipt_key_id:str,timeout:float=3.0,max_response:int=16384):
        parsed=urlsplit(endpoint)
        if (parsed.scheme!='https' or parsed.hostname != allowed_host or not allowed_host
            or parsed.username or parsed.password or parsed.fragment or parsed.query
            or parsed.path not in ('','/')
            or isinstance(timeout,bool) or not 0.1<=timeout<=10 or not 512<=max_response<=MAX_BYTES):
            raise ValueError('untrusted HTTPS endpoint')
        self.host,self.port,self.endpoint=parsed.hostname,parsed.port or 443,endpoint
        self.ca_file,self.store,self.key_id,self.timeout,self.max_response=ca_file,store,receipt_key_id,timeout,max_response
        if (self.host,self.key_id) not in store.receipt_secrets:
            raise ValueError('recipient key unprovisioned')

    def _send(self,request:dict):
        secret=self.store.receipt_secrets[(self.host,self.key_id)]
        encoded=json.dumps(signed_request(request,secret),sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf-8')
        if len(encoded)>MAX_BYTES:
            raise RemoteTransportError('request too large')
        ctx=ssl.create_default_context(cafile=self.ca_file)
        ctx.check_hostname=True
        conn=http.client.HTTPSConnection(self.host,self.port,timeout=self.timeout,context=ctx)
        try:
            conn.request('POST','/v1/'+('delivery' if request['verb']=='deliver' else 'lookup'),body=encoded,
                         headers={'Content-Type':'application/json','Content-Length':str(len(encoded))})
            response=conn.getresponse()
            raw=response.read(self.max_response+1)
            if response.status!=200 or len(raw)>self.max_response:
                raise RemoteTransportError('remote refused or oversized response')
            data=json.loads(raw.decode('utf-8'))
            if type(data) is not dict or set(data)!=set(FIELDS)|{'hmac'}:
                raise RemoteTransportError('malformed signed receipt')
            return data
        except (OSError,TimeoutError,ValueError,UnicodeError,OverflowError) as exc:
            raise RemoteTransportError('remote response unavailable') from exc
        finally:
            conn.close()

    def _request(self,claim,tenant,realm,verb,payload=None):
        delivery=self.store.get_delivery(claim['operation_id'],tenant,realm)
        if not delivery or delivery['delivery_key']!=claim['delivery_key']:
            raise PermissionError('delivery unavailable')
        request={'audience':self.store.audience,'delivery_key':claim['delivery_key'],
                 'destination':self.host,'issued_at':int(time.time()),'key_id':self.key_id,
                 'nonce':claim['token'],'payload_sha256':delivery['payload_sha256'],
                 'tenant':tenant,'realm':realm,'operation_id':claim['operation_id'],'verb':verb}
        if payload is not None:request['payload']=payload
        return request

    def deliver_once(self,claim,tenant,realm):
        preflight=self.store.preflight_delivery(claim,tenant,realm)
        if not preflight:
            raise PermissionError('delivery revoked or expired')
        req=self._request(claim,tenant,realm,'deliver',preflight['payload'])
        try:
            receipt=self._send(req)
        except RemoteTransportError:
            self.store.mark_ambiguous(claim,tenant,realm)
            raise
        if receipt.get('status')!='DELIVERED':
            self.store.mark_ambiguous(claim,tenant,realm)
            raise RemoteTransportError('external outcome uncertain')
        try:
            return self.store.confirm_signed_receipt(claim,tenant,realm,receipt)
        except PermissionError:
            self.store.mark_ambiguous(claim,tenant,realm)
            raise

    def reconcile_once(self,claim,tenant,realm):
        req=self._request(claim,tenant,realm,'lookup')
        receipt=self._send(req)
        if receipt.get('status')!='DELIVERED':
            return False
        return self.store.confirm_signed_receipt(claim,tenant,realm,receipt)
