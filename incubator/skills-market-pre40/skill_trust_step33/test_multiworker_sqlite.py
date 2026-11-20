"""Separate OS processes on one shared SQLite volume (NOT separate hosts)."""
import json
import multiprocessing
import pathlib
import tempfile
import unittest
import uuid
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey,Ed25519PublicKey
from cryptography.hazmat.primitives import serialization
from signed_package import create
from durable_store import canonical_hash
from stage33_verified_receipts import VerifiedReceiptStore,sign_receipt
from signed_runtime_bridge import SignedLeaseStore

M=json.loads((pathlib.Path(__file__).parent/'skill_contract_v01'/'manifest.example.json').read_text())
M['output_schema']['properties']['contribution']['type']='string'


def _execute(path,pub,who,output):
    from isolated_runner import Limits
    from hardened_supervised_worker import HardenedSignedWorker
    store=SignedLeaseStore(path,{'pub':Ed25519PublicKey.from_public_bytes(pub)})
    try:
        worker=HardenedSignedWorker(store,{(M['skill_id'],M['version']):(M,'skill_unit_economics')},
                    limits=Limits(wall_seconds=5),heartbeat_interval=.1,lease_ttl=2)
        result=worker.work_once(who)
        output.put(result is not None and result[1] is not None)
    except BaseException as exc:
        output.put(('ERROR',type(exc).__name__))
    finally:store.close()


def _confirm(path,pub,claim,evidence,output):
    store=VerifiedReceiptStore(path,{'pub':Ed25519PublicKey.from_public_bytes(pub)},{('api.test','v1'):b'x'*32},'test')
    try:
        store.confirm_signed_receipt(claim,'tenantA','commercial',evidence)
        output.put(True)
    except PermissionError:
        output.put(False)
    except BaseException as exc:
        output.put(('ERROR',type(exc).__name__))
    finally:store.close()


class MultiProcessTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=str(pathlib.Path(self.tmp.name)/'db.sqlite')
        self.signer=Ed25519PrivateKey.generate();self.pub=self.signer.public_key().public_bytes(
            encoding=serialization.Encoding.Raw,format=serialization.PublicFormat.Raw)
        self.s=VerifiedReceiptStore(self.path,{'pub':self.signer.public_key()},{('api.test','v1'):b'x'*32},'test')
        blob=create({'manifest.json':json.dumps(M).encode()},M['skill_id'],M['version'],'pub',self.signer)
        self.s.install_signed(blob);self.s.activate('commercial','tenantA',M['skill_id'],M['version'])
        self.s.configure_budget('tenantA','commercial',M['skill_id'],0)
        self.s.register_receipt_key('api.test','v1','ACTIVE')
        plan=dict(operation_id=str(uuid.uuid4()),tenant_id='tenantA',realm='commercial',skill_id=M['skill_id'],version=M['version'],manifest_sha256=canonical_hash(M),estimated_cost_usd='0',idempotency_key=str(uuid.uuid4()))
        self.op=self.s.enqueue(plan,{'revenue':100,'variable_cost':30})[0]
    def tearDown(self):self.s.close();self.tmp.cleanup()
    def _processes(self,target,args_list):
        ctx=multiprocessing.get_context('spawn');q=ctx.Queue()
        ps=[ctx.Process(target=target,args=(*args,q)) for args in args_list]
        for p in ps:p.start()
        for p in ps:p.join(14)
        for p in ps:
            if p.is_alive():p.terminate();p.join(3)
            self.assertEqual(p.exitcode,0)
        results=[q.get(timeout=2) for _ in ps];q.close();return results
    def test_2_processes_at_most_one_execution_and_outbox(self):
        results=self._processes(_execute,[(self.path,self.pub,'one'),(self.path,self.pub,'two')])
        self.assertEqual(results.count(True),1)
        self.assertEqual(results.count(False),1)
        self.assertEqual(self.s.db.execute('SELECT COUNT(*) FROM stage33_outbox WHERE operation_id=?',(self.op,)).fetchone()[0],1)
    def test_2_processes_only_one_confirms_same_receipt(self):
        result=self._processes(_execute,[(self.path,self.pub,'one')])
        self.assertEqual(result,[True])
        self.s.bind_destination(self.op,'tenantA','commercial','api.test')
        claim=self.s.claim_delivery(self.op,'tenantA','commercial')
        receipt=sign_receipt(dict(audience='test',delivery_key=claim['delivery_key'],destination='api.test',
             issued_at=__import__('time').time().__int__(),key_id='v1',nonce=claim['token'],
             payload_sha256=self.s.get_delivery(self.op,'tenantA','commercial')['payload_sha256'],
             receipt='test-receipt',status='DELIVERED'),b'x'*32)
        results=self._processes(_confirm,[(self.path,self.pub,claim,receipt),(self.path,self.pub,claim,receipt)])
        self.assertEqual(results.count(True),1);self.assertEqual(results.count(False),1)
        self.assertEqual(self.s.db.execute('SELECT COUNT(*) FROM stage33_receipt_nonces').fetchone()[0],1)

if __name__=='__main__':unittest.main()
