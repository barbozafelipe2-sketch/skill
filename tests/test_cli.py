import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from skill_library import cli


class CliTests(unittest.TestCase):
    def test_empty_catalog(self):
        self.assertEqual(cli.catalog(), [])  # updated when import finishes

    def test_validate_all_empty(self):
        self.assertEqual(cli.validate_all([]), 0)

    def test_install_rejects_symlink_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / 'foo').symlink_to(d)
            entry = {'id': 'foo', 'status': 'documented', 'kind': 'skill'}
            with patch('skill_library.cli.skill_bytes', return_value=b'foo'):
                with self.assertRaises(cli.SkillError):
                    cli.install(entry, d)

    def test_install_refuses_unmanaged_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / 'foo').mkdir()
            (d / 'foo' / 'SKILL.md').write_text('personal edits')
            entry = {'id': 'foo', 'status': 'documented', 'kind': 'skill'}
            with patch('skill_library.cli.skill_bytes', return_value=b'new'):
                with self.assertRaises(cli.SkillError):
                    cli.install(entry, d, replace=True)

    def test_install_and_idempotence(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry = {'id': 'foo', 'status': 'documented', 'kind': 'skill'}
            with patch('skill_library.cli.skill_bytes', return_value=b'---\nname: foo\n---\nhello'):
                d = Path(tmp)
                self.assertEqual(cli.install(entry, d), 'installed')
                self.assertEqual(cli.install(entry, d), 'unchanged')
                self.assertTrue((d / 'foo' / '.olyskill.json').exists())

    def test_dry_run_does_not_create_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'notcreated'
            with patch('skill_library.cli.catalog', return_value=[{'id':'foo','status':'documented','kind':'skill'}]), patch('skill_library.cli.skill_bytes', return_value=b'ok'):
                self.assertEqual(cli.main(['install', 'all', '--target', str(path), '--dry-run']), 0)
                self.assertFalse(path.exists())

    def test_unknown_skill_fails(self):
        self.assertEqual(cli.main(['show', 'does-not-exist']), 1)


if __name__ == '__main__':
    unittest.main()
