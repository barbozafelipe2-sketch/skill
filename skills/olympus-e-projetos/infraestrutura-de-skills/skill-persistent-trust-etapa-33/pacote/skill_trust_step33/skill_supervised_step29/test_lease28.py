import os,tempfile,unittest,time
from lease_control import LeaseStore,Heartbeat
from durable_store import NotClaimed

class LeaseTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.path=os.path.join(self.tmp.name,'db.sqlite');self.s=LeaseStore(self.path)
  self.s.db.execute("INSERT INTO operations(id,tenant,realm,idem_key,request_hash,plan_json,status,max_attempts,created_at) VALUES('o','t','commercial','k','h','{}','RUNNING',3,0)")
  self.s.db.execute("UPDATE operations SET worker='w',epoch=2,lease_until=200,attempts=1 WHERE id='o'")
  self.s.configure_budget('t','commercial','s',100)
  self.s.db.execute("INSERT INTO budget_reservations(operation_id,tenant,realm,skill_id,reserved_micro,state) VALUES('o','t','commercial','s',0,'RESERVED')")
 def tearDown(self):self.s.close();self.tmp.cleanup()
 def test_renew(self):self.assertTrue(self.s.renew('o','w',2,ttl=30,now=100));self.assertEqual(self.s.db.execute("SELECT lease_until FROM operations WHERE id='o'").fetchone()[0],130)
 def test_stale_worker(self):self.assertFalse(self.s.renew('o','w',1,now=100))
 def test_expired(self):self.assertFalse(self.s.renew('o','w',2,now=200))
 def test_wrong_owner(self):self.assertFalse(self.s.renew('o','other',2,now=100))
 def test_invalid_ttl(self):
  with self.assertRaises(ValueError):self.s.renew('o','w',2,ttl=0)
 def test_tenant_scope(self):self.assertEqual(self.s.request_cancel('o','commercial','other'),'NOT_FOUND')
 def test_running_cancel(self):
  self.assertEqual(self.s.request_cancel('o','commercial','t'),'REQUESTED')
  self.assertFalse(self.s.renew('o','w',2,now=100))
  with self.assertRaises(NotClaimed):self.s.finalize('o','w',2,{},now=100)
 def test_queued_cancel(self):
  self.s.db.execute("UPDATE operations SET status='QUEUED' WHERE id='o'")
  self.assertEqual(self.s.request_cancel('o','commercial','t'),'CANCELLED')
  self.assertEqual(self.s.get('o')['status'],'CANCELLED')
 def test_worker_settles_cancel(self):
  self.s.request_cancel('o','commercial','t');self.s.settle_cancelled('o','w',2)
  self.assertEqual(self.s.get('o')['status'],'CANCELLED')
 def test_reconcile_expired_cancel(self):
  self.s.request_cancel('o','commercial','t');self.assertEqual(self.s.reconcile_cancellations(now=201),1)
  self.assertEqual(self.s.get('o')['status'],'CANCELLED')
 def test_valid_lease_preserved(self):
  self.s.request_cancel('o','commercial','t');self.assertEqual(self.s.reconcile_cancellations(now=100),0)
 def test_reopen_persistence(self):
  self.s.request_cancel('o','commercial','t');s2=LeaseStore(self.path)
  self.assertEqual(s2.db.execute("SELECT cancel_requested FROM operations WHERE id='o'").fetchone()[0],1);s2.close()
 def test_heartbeat_loses_on_cancel(self):
  self.s.db.execute("UPDATE operations SET lease_until=? WHERE id='o'",(int(time.time())+10,))
  hb=Heartbeat(self.path,'o','w',2,ttl=10,interval=.05).start()
  self.s.request_cancel('o','commercial','t');time.sleep(.15);self.assertFalse(hb.stop());self.assertTrue(hb.lost)
 def test_heartbeat_renews(self):
  self.s.db.execute("UPDATE operations SET lease_until=? WHERE id='o'",(int(time.time())+10,))
  hb=Heartbeat(self.path,'o','w',2,ttl=30,interval=.05).start();time.sleep(.15);self.assertTrue(hb.stop())
  self.assertGreater(self.s.db.execute("SELECT lease_until FROM operations WHERE id='o'").fetchone()[0],int(time.time())+20)

if __name__=='__main__':unittest.main()
