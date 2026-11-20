"""Regression reproductions from the original stage-33 intake audit."""
import stat
import tempfile
import unittest
import unicodedata
import zipfile
from pathlib import Path

from check_stage33_zip import inspect_stage33


class IntakeHardeningTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'stage33.zip'

    def pack(self, entries, *, compression=zipfile.ZIP_DEFLATED):
        with zipfile.ZipFile(self.path, 'w', compression=compression) as z:
            for name, content in entries:
                z.writestr(name, content)

    def test_reject_dot_segments_aliasing_same_path(self):
        self.pack([('pkg/./trust.py', 'x=1'), ('pkg/trust.py', 'x=2')])
        with self.assertRaisesRegex(ValueError, 'ambiguous|unsafe'):
            inspect_stage33(self.path)

    def test_reject_redundant_slashes_aliasing_same_path(self):
        self.pack([('pkg//trust.py', 'x=1'), ('pkg/trust.py', 'x=2')])
        with self.assertRaisesRegex(ValueError, 'ambiguous|unsafe'):
            inspect_stage33(self.path)

    def test_reject_unicode_non_nfc_names(self):
        decomp = unicodedata.normalize('NFD', 'café.py')
        self.pack([(decomp, 'x=1')])
        with self.assertRaises(ValueError): inspect_stage33(self.path)

    def test_reject_file_symlink(self):
        with zipfile.ZipFile(self.path, 'w') as z:
            info=zipfile.ZipInfo('escape.py');info.create_system=3
            info.external_attr=(stat.S_IFLNK|0o777)<<16
            z.writestr(info,'/etc/passwd')
        with self.assertRaises(ValueError): inspect_stage33(self.path)

    def test_reject_fifo_special_file(self):
        with zipfile.ZipFile(self.path, 'w') as z:
            info=zipfile.ZipInfo('special.py');info.create_system=3
            info.external_attr=(stat.S_IFIFO|0o644)<<16
            z.writestr(info,'')
        with self.assertRaises(ValueError): inspect_stage33(self.path)

    def test_reject_corrupt_member_after_256k(self):
        self.pack([('pkg/publisher.py', b'A' * 350_000)], compression=zipfile.ZIP_STORED)
        data = bytearray(self.path.read_bytes())
        data[310_000] ^= 0x55
        self.path.write_bytes(data)
        with self.assertRaisesRegex(ValueError, 'integrity'):
            inspect_stage33(self.path)

    def test_reject_corrupt_noncode_member(self):
        self.pack([('assets/image.png', b'B' * 500_000)], compression=zipfile.ZIP_STORED)
        data = bytearray(self.path.read_bytes())
        data[400_000] ^= 0x33
        self.path.write_bytes(data)
        with self.assertRaisesRegex(ValueError, 'integrity'):
            inspect_stage33(self.path)

    def test_intact_long_member_passes_full_crc(self):
        self.pack([('src/trust.py', b'publisher sqlite revoke' + b'A' * 350_000)], compression=zipfile.ZIP_STORED)
        report = inspect_stage33(self.path)
        self.assertEqual(report['integrity'], 'FULL_MEMBERS_CRC_CHECKED')
        self.assertEqual(report['entries'], 1)
        self.assertIn('src/trust.py', report['matching_candidates']['publisher'])

    def test_accept_nested_source_and_binary_assets(self):
        self.pack([('src/worker.py','heartbeat revoke'),('assets/icon.png', b'\x00\x01\x02')])
        report=inspect_stage33(self.path)
        self.assertEqual(report['source_files'],1)
        self.assertEqual(report['entries'],2)

    def test_no_file_mutation_on_scan(self):
        self.pack([('tests/test_publisher.py','assert True')])
        before=self.path.read_bytes()
        inspect_stage33(self.path)
        self.assertEqual(self.path.read_bytes(),before)


if __name__=='__main__':
    unittest.main()
