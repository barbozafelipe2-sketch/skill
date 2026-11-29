import tempfile, pathlib, unittest, threading
from supervisor import Supervisor, SupervisorConfig
from unified_store import UnifiedStore

class FakeWorker:
 def __init__(self, results=()): self.results=list(results);self.calls=0
 def work_once(self,*args,**kwargs):
  self.calls+=1
  return self.results.pop(0) if self.results else None

class SupervisorTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.store=UnifiedStore(str(pathlib.Path(self.temp.name)/'test.sqlite'))
 def tearDown(self): self.store.close();self.temp.cleanup()
 def test_idle(self):
  s=Supervisor(FakeWorker(),self.store);s.run(max_ticks=2);self.assertEqual(s.stats['idle'],2)
 def test_worked(self):
  s=Supervisor(FakeWorker([('op',{})]),self.store);s.tick();self.assertEqual(s.stats['worked'],1)
 def test_initial_recovery(self):
  s=Supervisor(FakeWorker(),self.store);s.tick();self.assertEqual(s.stats['recoveries'],1)
 def test_recovery_schedule(self):
  clock=[0.];s=Supervisor(FakeWorker(),self.store,clock=lambda:clock[0],config=SupervisorConfig(recovery_seconds=10));s.tick();clock[0]=9;s.tick();self.assertEqual(s.stats['recoveries'],1);clock[0]=10;s.tick();self.assertEqual(s.stats['recoveries'],2)
 def test_stop_before_tick(self):
  w=FakeWorker();s=Supervisor(w,self.store);s.stop();s.run(max_ticks=5);self.assertEqual(w.calls,0)
 def test_zero_ticks(self):
  w=FakeWorker();s=Supervisor(w,self.store);s.run(max_ticks=0);self.assertEqual(w.calls,0)
 def test_worker_exception(self):
  class Broken:
   def work_once(self,*a,**kw): raise RuntimeError('oops')
  s=Supervisor(Broken(),self.store);self.assertFalse(s.tick());self.assertEqual(s.stats['errors'],1)
 def test_recovery_exception_fail_closed(self):
  self.store.db.execute('DROP TABLE budget_reservations');w=FakeWorker();s=Supervisor(w,self.store);self.assertFalse(s.tick());self.assertEqual(w.calls,0);self.assertEqual(s.stats['errors'],1)
 def test_recovery_retry(self):
  self.store.db.execute('DROP TABLE budget_reservations');w=FakeWorker();s=Supervisor(w,self.store);s.tick();self.store.db.execute('CREATE TABLE budget_reservations(operation_id TEXT,state TEXT)');s.tick();self.assertEqual(s.stats['recoveries'],1)
 def test_invalid_config(self):
  with self.assertRaises(ValueError):SupervisorConfig(poll_seconds=0)
  with self.assertRaises(ValueError):SupervisorConfig(lease_seconds=0)
  with self.assertRaises(ValueError):SupervisorConfig(batch_size=0)
 def test_invalid_ticks(self):
  with self.assertRaises(ValueError):Supervisor(FakeWorker(),self.store).run(max_ticks=-1)
 def test_stop_interrupts_wait(self):
  s=Supervisor(FakeWorker(),self.store,config=SupervisorConfig(poll_seconds=5));t=threading.Thread(target=s.run);t.start();s.stop();t.join(timeout=1);self.assertFalse(t.is_alive())
if __name__=='__main__':unittest.main()
