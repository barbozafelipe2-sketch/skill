import hashlib
import tempfile
import unittest
import zipfile
from pathlib import Path

from safety_gate import assess_release, AuditReport, PROOF_NAMES


class GateArchiveIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
        self.p=Path(self.t.name)/'base33.zip'
        self.audit=AuditReport('skillmarket.stage39.audit.v1',{},(),True)
        self.evidence={x:'https://example.org/independent/'+x for x in PROOF_NAMES}

    def gate(self):
        return assess_release(self.audit, original_stage33_zip=self.p,
                              original_stage33_sha256=hashlib.sha256(self.p.read_bytes()).hexdigest(),
                              independent_evidence=self.evidence)

    def test_matching_hash_but_not_zip_cannot_qualify_for_review(self):
        self.p.write_bytes(b'crafted fixture')
        g=self.gate()
        self.assertEqual(g.decision,'BLOCKED')
        self.assertIn('ORIGINAL_STAGE33_STATIC_INTAKE_REJECTED',g.blockers)

    def test_matching_hash_for_path_traversal_archive_cannot_qualify(self):
        with zipfile.ZipFile(self.p,'w') as z: z.writestr('../escape.py','pass')
        g=self.gate()
        self.assertEqual(g.decision,'BLOCKED')

    def test_matching_hash_for_corrupted_crc_cannot_qualify(self):
        with zipfile.ZipFile(self.p,'w',compression=zipfile.ZIP_STORED) as z:
            z.writestr('src/publisher.py',b'A'*300000)
        b=bytearray(self.p.read_bytes());b[285000]^=0x01;self.p.write_bytes(b)
        g=self.gate()
        self.assertEqual(g.decision,'BLOCKED')

    def test_empty_zip_does_not_qualify_for_review(self):
        with zipfile.ZipFile(self.p,'w'):
            pass
        g=self.gate()
        self.assertEqual(g.decision,'BLOCKED')
        self.assertIn('ORIGINAL_STAGE33_SOURCE_LAYOUT_INCOMPLETE',g.blockers)

    def test_irrelevant_zip_does_not_qualify_for_review(self):
        with zipfile.ZipFile(self.p,'w') as z:
            z.writestr('README.md','Hello world')
        g=self.gate()
        self.assertEqual(g.decision,'BLOCKED')
        self.assertIn('ORIGINAL_STAGE33_SOURCE_LAYOUT_INCOMPLETE',g.blockers)

    def test_clean_archive_allows_only_independent_review_not_approval(self):
        with zipfile.ZipFile(self.p,'w') as z:
            z.writestr('src/publisher.py','sqlite publisher revoke')
            z.writestr('tests/test_publisher.py','pass')
        g=self.gate()
        self.assertEqual(g.decision,'INDEPENDENT_REVIEW_REQUIRED')
        self.assertFalse(g.automated_production_approval)

if __name__=='__main__':unittest.main()
