from test_signed_unified32 import SignedPipelineTests
from signed_unified import SignedUnifiedWorker,SignedUnifiedStore
import unittest

class TrustTests(SignedPipelineTests):
 def test_revocation_survives_reopen(self):
  self.s.revoke('publisher');self.s.close();self.s=SignedUnifiedStore(self.path,self.trust)
  self.assertFalse(self.s.trusted(self.sid,self.ver))
  with self.assertRaises(PermissionError):self.s.enqueue(self.plan(),{'revenue':100,'variable_cost':30})
 def test_revoke_blocks_activation(self):
  self.s.revoke('publisher')
  with self.assertRaises(PermissionError):self.s.activate('commercial','tenant1',self.sid,self.ver)
 def test_revoke_blocks_claim_without_running(self):
  op,_=self.s.enqueue(self.plan(),{'revenue':100,'variable_cost':30})
  self.s.revoke('publisher')
  w=SignedUnifiedWorker(self.s,{(self.sid,self.ver):(self.manifest,'skill_unit_economics')})
  self.assertIsNone(w.claim('w',now=100))
  self.assertEqual(self.s.get(op)['status'],'FAILED')
 def test_key_substitution_rejected(self):
  from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
  self.s.close()
  with self.assertRaises(ValueError):SignedUnifiedStore(self.path,{'publisher':Ed25519PrivateKey.generate().public_key()})
  self.s=SignedUnifiedStore(self.path,self.trust)
 def test_revocation_is_idempotent(self):
  self.s.revoke('publisher');self.s.revoke('publisher')
  self.assertFalse(self.s.trusted(self.sid,self.ver))
 def test_revocation_rejects_reinstall(self):
  self.s.revoke('publisher')
  with self.assertRaises(PermissionError):self.s.install_signed(self.blob)
if __name__=='__main__':unittest.main()
