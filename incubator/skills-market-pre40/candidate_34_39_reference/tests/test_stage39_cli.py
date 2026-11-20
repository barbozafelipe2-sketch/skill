import json
import subprocess
import sys
import unittest
from pathlib import Path


class Stage39CliTests(unittest.TestCase):
    def test_missing_database_outputs_redacted_no_go(self):
        root = Path(__file__).resolve().parents[1]
        p = subprocess.run([sys.executable,'stage39_report.py','--delivery-db','nonexistent-database.sqlite3'],
                           cwd=root,capture_output=True,text=True,timeout=10)
        self.assertEqual(p.returncode,2)
        result = json.loads(p.stdout)
        self.assertEqual(result['gate']['decision'],'BLOCKED')
        self.assertFalse(result['gate']['automated_production_approval'])
        self.assertEqual(p.stderr,'')

    def test_no_magic_flag_to_approve_production(self):
        root = Path(__file__).resolve().parents[1]
        p = subprocess.run([sys.executable,'stage39_report.py','--delivery-db','x', '--force-deploy'],
                           cwd=root,capture_output=True,text=True,timeout=10)
        self.assertNotEqual(p.returncode,0)
        self.assertNotIn('APPROVED',p.stdout)

if __name__=='__main__': unittest.main()
