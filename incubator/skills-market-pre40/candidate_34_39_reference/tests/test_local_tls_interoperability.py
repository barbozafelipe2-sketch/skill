"""Real local TLS handshake; NOT external/public HTTPS staging certification."""
from __future__ import annotations

import http.client
import os
import socket
import ssl
import subprocess
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from key_rotation import KeyPolicyStore
from remote_reconciliation import RemoteLookup
from verified_recipient import VerifiedRecipient, RecipientRequestError
from rotating_evidence_client import PolicyBoundSignedEvidenceAdapter
from signed_evidence_adapter import HTTPResponse, EvidenceAuthenticationError

HOST='test-evidence.example.org'
REQ=b'q'*32
RESP=b'z'*32


def permit(operation,actor,*rest):
    return actor=='local-test-admin'


class TLSTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory()
        d=Path(cls.tmp.name)
        cert,key=d/'cert.pem',d/'key.pem'
        # Test-only self-signed SAN certificate. The private key is not shipped.
        subprocess.run(['openssl','req','-new','-x509','-noenc', '-newkey','rsa:2048',
                        '-subj','/CN='+HOST,'-addext','subjectAltName=DNS:'+HOST,
                        '-days','1','-keyout',str(key),'-out',str(cert)],
                       check=True,capture_output=True,timeout=15)
        cls.cert=str(cert)
        cls.server_store=KeyPolicyStore(d/'server.sqlite',authorizer=permit)
        cls.client_store=KeyPolicyStore(d/'client.sqlite',authorizer=permit)
        now=time.time()
        for store,purpose,kid,secret in [
            (cls.client_store,'REQUEST_SIGN','request-1',REQ),
            (cls.client_store,'RESPONSE_VERIFY','response-1',RESP),
            (cls.server_store,'REQUEST_VERIFY','request-1',REQ),
            (cls.server_store,'RESPONSE_SIGN','response-1',RESP),
        ]:
            store.provision(provider='vendor',audience='market',purpose=purpose,key_id=kid,
                            secret=secret,actor='local-test-admin')
            store.rotate(provider='vendor',audience='market',purpose=purpose,key_id=kid,
                         actor='local-test-admin',now=now)
        cls.secret_client={('REQUEST_SIGN','request-1'):REQ,('RESPONSE_VERIFY','response-1'):RESP}
        cls.secret_server={('REQUEST_VERIFY','request-1'):REQ,('RESPONSE_SIGN','response-1'):RESP}
        cls.recipient=VerifiedRecipient(policies=cls.server_store,provider='vendor',audience='market',
                secret_resolver=lambda p,k:cls.secret_server[p,k],
                status_lookup=lambda k:RemoteLookup('DELIVERED',k,'a'*64,'receipt-tls-ok'),
                clock=time.time)
        recipient=cls.recipient
        class Handler(BaseHTTPRequestHandler):
            protocol_version='HTTP/1.1'
            def do_GET(self):
                try:
                    response=recipient.handle(method='GET',url=self.path,headers=tuple(self.headers.items()))
                except RecipientRequestError:
                    self.send_response(403);self.send_header('Content-Length','0');self.end_headers();return
                self.send_response(response.status)
                for key,value in response.headers.items():self.send_header(key,value)
                self.send_header('Content-Length',str(len(response.body)))
                self.end_headers()
                self.wfile.write(response.body)
            def log_message(self,*args): pass
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        cls.port=cls.server.server_port
        ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(str(cert),str(key))
        cls.server.socket=ctx.wrap_socket(cls.server.socket,server_side=True)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join(timeout=3)
        cls.tmp.cleanup()

    def transport(self,url,headers,timeout,max_bytes):
        parsed=urlsplit(url)
        if parsed.hostname!=HOST:raise AssertionError('host pin mismatch')
        ctx=ssl.create_default_context(cafile=self.cert)
        with socket.create_connection(('127.0.0.1',self.port),timeout=timeout) as sock:
            with ctx.wrap_socket(sock,server_hostname=HOST) as tls:
                tls.sendall((f'GET {parsed.path}?{parsed.query} HTTP/1.1\r\n'
                             f'Host: {HOST}\r\nConnection: close\r\n'
                             +''.join(f'{k}: {v}\r\n' for k,v in headers.items())+'\r\n').encode('ascii'))
                response=http.client.HTTPResponse(tls)
                response.begin()
                return HTTPResponse(response.status,tuple(response.getheaders()),
                                    response.read(max_bytes+1))

    def client(self,transport=None,nonce_factory=None):
        return PolicyBoundSignedEvidenceAdapter(key_store=self.client_store,
             secret_resolver=lambda p,k:self.secret_client[(p,k)],
             endpoint=f'https://{HOST}/v1/delivery-status',allowed_host=HOST,
             provider='vendor',audience='market',
             transport=transport or self.transport,timeout_seconds=3,
             nonce_factory=nonce_factory)

    def test_real_local_tls_signed_readonly_roundtrip(self):
        result=self.client().lookup(idempotency_key='tls-test-key')
        self.assertEqual(result.status,'DELIVERED')
        self.assertEqual(result.receipt,'receipt-tls-ok')

    def test_untrusted_certificate_hostname_is_rejected(self):
        ctx=ssl.create_default_context(cafile=self.cert)
        with socket.create_connection(('127.0.0.1',self.port),timeout=3) as raw:
            with self.assertRaises(ssl.SSLCertVerificationError):
                ctx.wrap_socket(raw,server_hostname='wrong.example.org')

    def test_tls_client_replay_is_rejected_by_server_nonce_ledger(self):
        client=self.client(nonce_factory=lambda:'e'*32)
        # Always the same nonce. First request succeeds, second gets 403.
        self.assertEqual(client.lookup(idempotency_key='replay-test-key').status,'DELIVERED')
        with self.assertRaises(EvidenceAuthenticationError):
            client.lookup(idempotency_key='replay-test-key')

    def test_bad_authentication_rejected_by_real_tls_receiver(self):
        def tamper(url,headers,timeout,max_bytes):
            headers=dict(headers)
            headers['X-Skill-Request-Signature']='0'*64
            return self.transport(url,headers,timeout,max_bytes)
        with self.assertRaises(EvidenceAuthenticationError):
            self.client(transport=tamper).lookup(idempotency_key='tampered-tls-key')

if __name__=='__main__':unittest.main()
