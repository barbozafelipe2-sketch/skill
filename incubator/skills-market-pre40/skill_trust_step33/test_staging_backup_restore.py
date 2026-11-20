import json
import pathlib
import tempfile
import unittest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from stage33_verified_receipts import VerifiedReceiptStore
from staging_backup_restore import staging_backup,staging_restore_dry_run

class StagingRestoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=pathlib.Path(self.tmp.name)
        self.dbpath=self.root/'active.sqlite'
        self.signer=Ed25519PrivateKey.generate()
        self.store=VerifiedReceiptStore(str(self.dbpath),{'pub':self.signer.public_key()},{('api.test','v1'):b'x'*32},'test')
        self.store.register_receipt_key('api.test','v1','ACTIVE')
    def tearDown(self):self.store.close();self.tmp.cleanup()
    def test_backup_and_dry_run_restore_without_mutating_live(self):
        dst=self.root/'backup.sqlite';out=staging_backup(str(self.dbpath),str(dst))
        restored=staging_restore_dry_run(str(dst))
        self.assertEqual(restored['restored_sha256'],out['sha256'])
        self.assertTrue(restored['same_backup_bytes'])
        self.assertFalse(restored['production_modified'])
        self.assertEqual(restored['table_counts'],out['table_counts'])
    def test_backup_never_overwrites_existing(self):
        path=self.root/'backup.sqlite'
        staging_backup(str(self.dbpath),str(path))
        with self.assertRaises(ValueError):staging_backup(str(self.dbpath),str(path))
    def test_backup_cannot_use_same_path(self):
        with self.assertRaises(ValueError):staging_backup(str(self.dbpath),str(self.dbpath))
    def test_corrupt_backup_fails_restore(self):
        bad=self.root/'bad.sqlite';bad.write_bytes(b'not-a-sqlite-db')
        with self.assertRaises(Exception):staging_restore_dry_run(str(bad))

if __name__=='__main__':unittest.main()
