import unittest,tempfile,hashlib,json,time
from pathlib import Path
from catalog import Catalog,pack
BASE=json.loads((Path(__file__).parent/'skill_contract_v01/manifest.example.json').read_text())
class LeaseFencingTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.cat=Catalog(Path(self.tmp.name)/'c.sqlite');b=pack(BASE);self.cat.install(b,hashlib.sha256(b).hexdigest());self.sid=BASE['skill_id'];self.ver=BASE['version'];self.cat.activate('commercial','t',self.sid,self.ver)
 def test_expired_lease_recovers(self):
  with self.cat.execution_lease('commercial','t',self.sid,self.ver,'a',ttl=1,now=time.time()-100):
   self.assertEqual(self.cat.recover_expired_leases(),1)
   self.assertTrue(self.cat.deactivate('commercial','t',self.sid))
 def test_stale_release_cannot_delete_new_lease(self):
  with self.cat.execution_lease('commercial','t',self.sid,self.ver,'same',ttl=1,now=time.time()-100):
   with self.cat.execution_lease('commercial','t',self.sid,self.ver,'same',ttl=60):
    pass
   with self.cat.execution_lease('commercial','t',self.sid,self.ver,'new',ttl=60):
    with self.assertRaisesRegex(ValueError,'active execution lease'):self.cat.deactivate('commercial','t',self.sid)
 def test_renew_rejects_stale_token(self):
  with self.cat.execution_lease('commercial','t',self.sid,self.ver,'a') as token:
   self.assertFalse(self.cat.renew_lease('a','incorrect'))
   self.assertTrue(self.cat.renew_lease('a',token))
 def test_active_lease_not_reaped(self):
  with self.cat.execution_lease('commercial','t',self.sid,self.ver,'a'):
   self.assertEqual(self.cat.recover_expired_leases(),0)
   with self.assertRaisesRegex(ValueError,'active execution lease'):self.cat.deactivate('commercial','t',self.sid)
 def test_legacy_null_lease_requires_manual_review(self):
  with self.cat._db() as db:db.execute('INSERT INTO execution_leases(realm,tenant,skill_id,operation_id) VALUES(?,?,?,?)',('commercial','t',self.sid,'legacy'))
  self.assertEqual(self.cat.recover_expired_leases(),0)
  with self.assertRaisesRegex(ValueError,'active execution lease'):self.cat.deactivate('commercial','t',self.sid)
if __name__=='__main__':unittest.main()
