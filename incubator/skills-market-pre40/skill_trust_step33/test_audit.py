import unittest,tempfile,os
from durable_store import Store,Conflict,NotClaimed
from audit import Audit

class AuditTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.path=os.path.join(self.temp.name,'db.sqlite');self.s=Store(self.path);self.a=Audit(self.s)
  self.p={'operation_id':'op1','tenant_id':'tenantA','realm':'commercial','idempotency_key':'idem1','skill_id':'olympus.unit-economics','version':'1.0.0'}
 def tearDown(self):self.s.close();self.temp.cleanup()
 def add(self):return self.s.enqueue(self.p,{'revenue':100,'variable_cost':30},now=10)
 def events(self):return self.a.events('op1',tenant='tenantA',realm='commercial')
 def test_insert(self):self.add();self.assertEqual([e['event_type'] for e in self.events()],['CREATED'])
 def test_claim_and_finish(self):
  self.add();op,epoch=self.s.claim('worker1',now=11);self.s.finalize(op,'worker1',epoch,{'contribution':70},now=12)
  self.assertEqual([e['event_type'] for e in self.events()],['CREATED','CLAIMED','SUCCEEDED'])
 def test_retry_and_success(self):
  self.add();op,e=self.s.claim('w',now=11);self.s.fail(op,'w',e,'temporary',backoff=0,now=12);op,e=self.s.claim('w2',now=13);self.s.finalize(op,'w2',e,{},now=14)
  self.assertEqual([v['event_type'] for v in self.events()],['CREATED','CLAIMED','RETRY_QUEUED','CLAIMED','SUCCEEDED'])
 def test_duplicate_no_extra_event(self):self.add();self.add();self.assertEqual(len(self.events()),1)
 def test_conflict_no_extra_event(self):
  self.add()
  with self.assertRaises(Conflict):self.s.enqueue(self.p,{'revenue':101},now=10)
  self.assertEqual(len(self.events()),1)
 def test_cross_tenant_hidden(self):self.add();self.assertEqual(self.a.events('op1',tenant='tenantB',realm='commercial'),[])
 def test_cross_realm_hidden(self):self.add();self.assertEqual(self.a.events('op1',tenant='tenantA',realm='personal'),[])
 def test_metrics_scoped(self):self.add();self.assertEqual(self.a.metrics(tenant='tenantA',realm='commercial')['status_counts'],{'QUEUED':1});self.assertEqual(self.a.metrics(tenant='tenantB',realm='commercial')['status_counts'],{})
 def test_persist_restart(self):
  self.add();self.s.close();self.s=Store(self.path);self.a=Audit(self.s);self.assertEqual(len(self.events()),1)
 def test_stale_worker_does_not_log_success(self):
  self.add();op,e=self.s.claim('w1',ttl=2,now=11);op,e2=self.s.claim('w2',now=14)
  with self.assertRaises(NotClaimed):self.s.finalize(op,'w1',e,{},now=15)
  self.assertNotIn('SUCCEEDED',[v['event_type'] for v in self.events()]);self.assertEqual(e2,e+1)
 def test_no_history_for_pre_migration(self):
  self.add();self.s.db.execute('DELETE FROM operation_events');self.assertEqual(self.a.check_consistency(tenant='tenantA',realm='commercial'),['op1'])
 def test_limit(self):
  self.add();self.assertEqual(len(self.a.events('op1',tenant='tenantA',realm='commercial',limit=1)),1)
  with self.assertRaises(ValueError):self.a.events('op1',tenant='tenantA',realm='commercial',limit=0)
 def test_failed_max_attempts(self):
  self.s.enqueue(self.p,{},max_attempts=1,now=10);op,e=self.s.claim('w',now=11);self.s.fail(op,'w',e,'bad',now=12)
  self.assertEqual(self.events()[-1]['event_type'],'FAILED')
 def test_heartbeat_no_event(self):
  self.add();op,e=self.s.claim('w',now=11);self.assertTrue(self.s.heartbeat(op,'w',e,now=12));self.assertEqual(len(self.events()),2)
 def test_transactional_rollback(self):
  self.add();self.s.db.execute('BEGIN IMMEDIATE');self.s.db.execute("UPDATE operations SET status='FAILED' WHERE id='op1'");self.s.db.execute('ROLLBACK');self.assertEqual(len(self.events()),1)
if __name__=='__main__':unittest.main()
