import unittest,tempfile,os
from durable_store import Store,Conflict,NotClaimed

P={'operation_id':'op1','tenant_id':'tenant1','realm':'commercial','idempotency_key':'key1','skill_id':'unit-economics','version':'0.1.0'}
class TestStore(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.path=os.path.join(self.tmp.name,'db.sqlite');self.s=Store(self.path)
 def tearDown(self):self.s.close();self.tmp.cleanup()
 def test_enqueue_and_duplicate(self):
  self.assertEqual(self.s.enqueue(P,{'x':1},now=1),('op1',True));self.assertEqual(self.s.enqueue(P,{'x':1},now=2),('op1',False))
 def test_conflicting_payload(self):
  self.s.enqueue(P,{'x':1});self.assertRaises(Conflict,self.s.enqueue,P,{'x':2})
 def test_same_key_different_realm(self):
  self.s.enqueue(P,{});q={**P,'realm':'personal','operation_id':'op2'};self.assertEqual(self.s.enqueue(q,{})[1],True)
 def test_claim_and_finalize(self):
  self.s.enqueue(P,{},now=1);op,e=self.s.claim('w1',now=2);self.s.finalize(op,'w1',e,{'ok':1},now=3);self.assertEqual(self.s.get(op)['status'],'SUCCEEDED')
 def test_only_one_claim(self):
  self.s.enqueue(P,{},now=1);other=Store(self.path)
  try:self.assertIsNotNone(self.s.claim('w1',now=2));self.assertIsNone(other.claim('w2',now=2))
  finally:other.close()
 def test_fencing_after_expiry(self):
  self.s.enqueue(P,{},now=1);_,e1=self.s.claim('w1',ttl=5,now=2);_,e2=self.s.claim('w2',ttl=5,now=7);self.assertGreater(e2,e1);self.assertRaises(NotClaimed,self.s.finalize,'op1','w1',e1,{},8);self.s.finalize('op1','w2',e2,{},8)
 def test_expired_worker_cannot_heartbeat(self):
  self.s.enqueue(P,{},now=1);_,e=self.s.claim('w',ttl=2,now=2);self.assertFalse(self.s.heartbeat('op1','w',e,now=4))
 def test_retry(self):
  self.s.enqueue(P,{},now=1);_,e=self.s.claim('w',now=2);self.s.fail('op1','w',e,'temporary',backoff=10,now=3);self.assertIsNone(self.s.claim('w2',now=12));self.assertIsNotNone(self.s.claim('w2',now=13))
 def test_terminal_failure(self):
  self.s.enqueue(P,{},max_attempts=1,now=1);_,e=self.s.claim('w',now=2);self.s.fail('op1','w',e,'bad',now=3);self.assertEqual(self.s.get('op1')['status'],'FAILED')
 def test_persists_after_reopen(self):
  self.s.enqueue(P,{},now=1);self.s.close();self.s=Store(self.path);self.assertEqual(self.s.get('op1')['status'],'QUEUED')
 def test_exhausted_expired_lease_reaped(self):
  self.s.enqueue(P,{},max_attempts=1,now=1);self.s.claim('w',ttl=2,now=2);self.assertIsNone(self.s.claim('w2',now=4));self.assertEqual(self.s.get('op1')['status'],'FAILED')
 def test_invalid_plan(self):self.assertRaises(ValueError,self.s.enqueue,{}, {})
 def test_reused_id_conflict(self):
  self.s.enqueue(P,{});self.assertRaises(Exception,self.s.enqueue,{**P,'idempotency_key':'other'}, {})
if __name__=='__main__':unittest.main()
