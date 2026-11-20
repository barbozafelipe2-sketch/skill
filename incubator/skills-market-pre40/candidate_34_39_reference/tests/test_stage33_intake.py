import tempfile
from pathlib import Path
import unittest
import zipfile

from check_stage33_zip import inspect_stage33

class Stage33IntakeTests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.p=Path(self.t.name)/'incoming.zip'

    def test_static_inventory_without_code_execution(self):
        with zipfile.ZipFile(self.p,'w') as z:
            z.writestr('src/trust.py', 'class PublisherTrust: pass\n# sqlite revoke worker heartbeat')
            z.writestr('tests/test_trust.py','def test_revocation(): pass')
        r=inspect_stage33(self.p)
        self.assertEqual(r['source_files'],2)
        self.assertEqual(r['status'],'STATIC_INVENTORY_ONLY_NOT_INTEGRATED')
        self.assertIn('src/trust.py',r['matching_candidates']['sqlite'])

    def test_rejects_archive_path_traversal(self):
        with zipfile.ZipFile(self.p,'w') as z:
            z.writestr('../escape.py','print("unsafe")')
        with self.assertRaises(ValueError):inspect_stage33(self.p)

    def test_rejects_duplicate_names_case_insensitively(self):
        with zipfile.ZipFile(self.p,'w') as z:
            z.writestr('A.py','pass')
            z.writestr('a.PY','pass')
        with self.assertRaises(ValueError):inspect_stage33(self.p)

if __name__=='__main__':unittest.main()
