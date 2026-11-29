import unittest,tempfile,os,threading,uuid
from budget import BudgetStore,BudgetExceeded,InvalidAmount
from durable_store import Conflict,NotClaimed

class BudgetTests(unittest.TestCase):
 def setUp(self):
  fd,self.path=tempfile.mkstemp();os.close(fd)
  self.s=BudgetStore(self.path);self.s.configure_budget('t','commercial','skill',1000000)
 def tearDown(self):
  self.s.close();os.remove(self.path)
 def plan(self,key='k',estimate='0.4',tenant='t',realm='commercial',skill='skill'):
  return dict(operation_id=str(uuid.uuid4()),tenant_id=tenant,realm=realm,skill_id=skill,version='1',idempotency_key=key,estimated_cost_usd=estimate)
 def test_reserve(self):
  self.s.enqueue(self.plan(),{});self.assertEqual(self.s.budget_status('t','commercial','skill')['reserved_micro'],400000)
 def test_limit(self):
  self.s.enqueue(self.plan(),{});
  with self.assertRaises(BudgetExceeded):self.s.enqueue(self.plan('k2','0.7'),{})
 def test_idempotent_no_second_reservation(self):
  p=self.plan();a=self.s.enqueue(p,{});b=self.s.enqueue(self.plan(),{});self.assertEqual((a[0],False),b);self.assertEqual(self.s.budget_status('t','commercial','skill')['reserved_micro'],400000)
 def test_conflict(self):
  self.s.enqueue(self.plan(),{});
  with self.assertRaises(Conflict):self.s.enqueue(self.plan(estimate='0.5'),{})
 def test_missing_budget(self):
  with self.assertRaises(BudgetExceeded):self.s.enqueue(self.plan(tenant='other'),{})
 def test_missing_estimate(self):
  p=self.plan();del p['estimated_cost_usd']
  with self.assertRaises(InvalidAmount):self.s.enqueue(p,{})
 def test_bad_precision(self):
  with self.assertRaises(InvalidAmount):self.s.enqueue(self.plan(estimate='0.0000001'),{})
 def test_success_settle(self):
  op,_=self.s.enqueue(self.plan(),{});claimed=self.s.claim('w');self.s.finalize(*claimed[:1],'w',claimed[1],{'ok':True},actual_micro=200000)
  self.assertEqual(self.s.budget_status('t','commercial','skill'),dict(limit_micro=1000000,reserved_micro=0,spent_micro=200000))
 def test_overestimate_rollback(self):
  op,_=self.s.enqueue(self.plan(),{});_,epoch=self.s.claim('w')
  with self.assertRaises(InvalidAmount):self.s.finalize(op,'w',epoch,{},actual_micro=500000)
  self.assertEqual(self.s.get(op)['status'],'RUNNING')
 def test_fail_release(self):
  op,_=self.s.enqueue(self.plan(),{},max_attempts=1);_,epoch=self.s.claim('w');self.s.fail(op,'w',epoch,'bad')
  self.assertEqual(self.s.budget_status('t','commercial','skill')['reserved_micro'],0)
 def test_retry_retains_reserve(self):
  op,_=self.s.enqueue(self.plan(),{});_,epoch=self.s.claim('w');self.s.fail(op,'w',epoch,'retry',backoff=0)
  self.assertEqual(self.s.budget_status('t','commercial','skill')['reserved_micro'],400000)
 def test_reopen(self):
  self.s.enqueue(self.plan(),{});self.s.close();self.s=BudgetStore(self.path)
  self.assertEqual(self.s.budget_status('t','commercial','skill')['reserved_micro'],400000)
 def test_reconcile_expired_terminal(self):
  op,_=self.s.enqueue(self.plan(),{},max_attempts=1,now=1);self.s.claim('w',ttl=1,now=1);self.s.claim('w2',now=3)
  self.assertEqual(self.s.reconcile_terminal(),1);self.assertEqual(self.s.reconcile_terminal(),0)
 def test_concurrency(self):
  results=[];barrier=threading.Barrier(4)
  def job(i):
   x=BudgetStore(self.path);barrier.wait()
   try:x.enqueue(self.plan(f'k{i}','0.4'),{});results.append('ok')
   except BudgetExceeded:results.append('limited')
   finally:x.close()
  threads=[threading.Thread(target=job,args=(i,)) for i in range(4)]
  for t in threads:t.start()
  for t in threads:t.join()
  self.assertEqual(results.count('ok'),2);self.assertEqual(results.count('limited'),2)
 def test_lower_budget_rejected(self):
  self.s.enqueue(self.plan(),{})
  with self.assertRaises(BudgetExceeded):self.s.configure_budget('t','commercial','skill',399999)

if __name__=='__main__':unittest.main()
