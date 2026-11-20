"""Real socket TLS in loopback: NOT an external HTTPS staging test."""
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import ssl
import subprocess
import tempfile
import threading
import time
import unittest
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from signed_package import create
from durable_store import canonical_hash
from isolated_runner import Limits
from signed_runtime_bridge import SignedSupervisedWorker
from stage33_verified_receipts import VerifiedReceiptStore
from stage33_tls_transport import DurableRecipient, TLSRecipientClient, RemoteTransportError, signed_request

M=json.loads((Path(__file__).parent/'skill_contract_v01'/'manifest.example.json').read_text())
M['output_schema']['properties']['contribution']['type']='string'
SECRET=b'test-only-TLS-staging-secret-not-production-'*2

class TLSTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp_dir=tempfile.TemporaryDirectory()
        d=Path(cls.tmp_dir.name)
        cert,key=d/'cert.pem',d/'key.pem'
        subprocess.run(['openssl','req','-new','-x509','-noenc','-newkey','rsa:2048',
          '-days','1','-subj','/CN=localhost','-addext','subjectAltName=DNS:localhost',
          '-keyout',str(key),'-out',str(cert)],check=True,timeout=15,capture_output=True)
        cls.cert=str(cert)
        cls.recipient=DurableRecipient(str(d/'recipient.sqlite'),{'v1':('tenantA',SECRET)},audience='market-test',destination='localhost')
        recipient=cls.recipient
        class Handler(BaseHTTPRequestHandler):
            protocol_version='HTTP/1.1'
            def do_POST(self):
                try:
                    if self.path not in ('/v1/delivery','/v1/lookup'):
                        raise PermissionError('wrong path')
                    length=self.headers.get('Content-Length','')
                    if not length.isascii() or not length.isdecimal() or not 1<=int(length)<=131072:
                        raise PermissionError('invalid length')
                    body=self.rfile.read(int(length))
                    request=json.loads(body)
                    if self.path!=('/v1/delivery' if request.get('verb')=='deliver' else '/v1/lookup'):
                        raise PermissionError('verb mismatch')
                    result=recipient.handle(request)
                    data=json.dumps(result,sort_keys=True,separators=(',',':')).encode('utf-8')
                    self.send_response(200)
                except Exception:
                    data=b'{}'
                    self.send_response(403)
                self.send_header('Content-Length',str(len(data)))
                self.send_header('Content-Type','application/json')
                self.end_headers()
                try:self.wfile.write(data)
                except OSError:pass
            def log_message(self,*args):pass
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        cls.port=cls.server.server_port
        ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(str(cert),str(key))
        cls.server.socket=ctx.wrap_socket(cls.server.socket,server_side=True)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join(3);cls.tmp_dir.cleanup()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=str(Path(self.tmp.name)/'stage33.sqlite')
        self.signer=Ed25519PrivateKey.generate();self.trust={'pub':self.signer.public_key()}
        self.store=VerifiedReceiptStore(self.path,self.trust,{('localhost','v1'):SECRET},'market-test')
        signed=create({'manifest.json':json.dumps(M).encode()},M['skill_id'],M['version'],'pub',self.signer)
        self.store.install_signed(signed);self.store.activate('commercial','tenantA',M['skill_id'],M['version'])
        self.store.configure_budget('tenantA','commercial',M['skill_id'],0)
        self.store.register_receipt_key('localhost','v1','ACTIVE')
        plan=dict(operation_id=str(uuid.uuid4()),tenant_id='tenantA',realm='commercial',skill_id=M['skill_id'],
                  version=M['version'],manifest_sha256=canonical_hash(M),estimated_cost_usd='0',idempotency_key=str(uuid.uuid4()))
        self.op=self.store.enqueue(plan,{'revenue':100,'variable_cost':30})[0]
        worker=SignedSupervisedWorker(self.store,{(M['skill_id'],M['version']):(M,'skill_unit_economics')},
                             limits=Limits(wall_seconds=5),heartbeat_interval=.1,lease_ttl=2)
        self.assertIsNotNone(worker.work_once('w')[1])
        self.store.bind_destination(self.op,'tenantA','commercial','localhost')
        self.client=TLSRecipientClient(endpoint=f'https://localhost:{self.port}',allowed_host='localhost',
                         ca_file=self.cert,store=self.store,receipt_key_id='v1')
    def tearDown(self):self.store.close();self.tmp.cleanup()
    def test_e2e_deliver_signed_receipt(self):
        c=self.store.claim_delivery(self.op,'tenantA','commercial')
        self.assertTrue(self.client.deliver_once(c,'tenantA','commercial'))
        self.assertEqual(self.store.get_delivery(self.op,'tenantA','commercial')['status'],'DELIVERED')
        with closing(sqlite3.connect(self.recipient.path)) as db:
            row=db.execute('SELECT tenant,payload_sha256 FROM received_deliveries WHERE delivery_key=?',(c['delivery_key'],)).fetchone()
        self.assertEqual(row[0],'tenantA')
        self.assertEqual(len(row[1]),64)
    def test_uncertain_lookup_never_resends(self):
        c=self.store.claim_delivery(self.op,'tenantA','commercial')
        # Simulate network success, then local crash before commit; send once directly.
        p=self.store.preflight_delivery(c,'tenantA','commercial')
        self.assertEqual(self.client._send(self.client._request(c,'tenantA','commercial','deliver',p['payload']))['status'],'DELIVERED')
        self.store.mark_ambiguous(c,'tenantA','commercial')
        r=self.store.start_readonly_reconciliation(self.op,'tenantA','commercial','localhost')
        self.assertTrue(self.client.reconcile_once(r,'tenantA','commercial'))
        with closing(sqlite3.connect(self.recipient.path)) as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM received_deliveries WHERE delivery_key=?',(c['delivery_key'],)).fetchone()[0],1)
    def test_wrong_certificate_hostname_fails(self):
        with self.assertRaises(ValueError):TLSRecipientClient(endpoint=f'https://evil.test:{self.port}',allowed_host='localhost',
                                     ca_file=self.cert,store=self.store,receipt_key_id='v1')
    def test_bad_request_signature_rejected(self):
        c=self.store.claim_delivery(self.op,'tenantA','commercial')
        req=self.client._request(c,'tenantA','commercial','lookup')
        raw=signed_request(req,SECRET);raw['request_hmac']='0'*64
        import http.client
        ctx=ssl.create_default_context(cafile=self.cert)
        conn=http.client.HTTPSConnection('localhost',self.port,context=ctx,timeout=3)
        try:
            conn.request('POST','/v1/lookup',body=json.dumps(raw).encode(),headers={'Content-Type':'application/json'})
            response=conn.getresponse()
            self.assertEqual(response.status,403)
            response.read()
        finally:conn.close()
    def test_request_replay_rejected_recipient(self):
        c=self.store.claim_delivery(self.op,'tenantA','commercial')
        req=self.client._request(c,'tenantA','commercial','lookup')
        self.client._send(req)
        with self.assertRaises(RemoteTransportError):self.client._send(req)
    def test_refuses_cross_tenant_delivery(self):
        c=self.store.claim_delivery(self.op,'tenantA','commercial')
        with self.assertRaises(PermissionError):self.client.deliver_once(c,'tenantB','commercial')
    def test_revoked_publisher_prevents_network(self):
        c=self.store.claim_delivery(self.op,'tenantA','commercial')
        self.store.revoke('pub')
        with self.assertRaises(PermissionError):self.client.deliver_once(c,'tenantA','commercial')
    def test_lookup_does_not_send_payload(self):
        c=self.store.claim_delivery(self.op,'tenantA','commercial')
        self.store.mark_ambiguous(c,'tenantA','commercial')
        r=self.store.start_readonly_reconciliation(self.op,'tenantA','commercial','localhost')
        self.assertFalse(self.client.reconcile_once(r,'tenantA','commercial'))
        self.assertEqual(self.store.get_delivery(self.op,'tenantA','commercial')['status'],'QUARANTINED')

if __name__=='__main__':unittest.main()

# Nonmatching tenant using a correctly authenticated shared service key is rejected.
def _test_recipient_tenant_pin(self):
    claim=self.store.claim_delivery(self.op,'tenantA','commercial')
    request=self.client._request(claim,'tenantA','commercial','lookup')
    request['tenant']='tenantB'
    with self.assertRaises(RemoteTransportError):
        self.client._send(request)
TLSTest.test_receiver_tenant_pin = _test_recipient_tenant_pin
