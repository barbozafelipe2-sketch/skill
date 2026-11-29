"""Tests for the explicit, read-only Olympus skill adapter."""
import unittest
from unittest.mock import patch

from skill_library import loader
from skill_library.cli import SkillError


class LoaderTests(unittest.TestCase):
    def setUp(self):
        self.entries = [
            {"id": "anatomia-funcional-exercicios", "title": "Anatomia funcional",
             "category": "vida", "subcategory": "saude", "description": "Anatomia funcional",
             "status": "documented", "sha256": "abc", "source": "internal"},
            {"id": "agent-payment-x402", "title": "Payment agent",
             "status": "experimental", "sha256": "def"},
            {"id": "imagegen", "title": "Image generation",
             "status": "documented", "sha256": "ghi"},
        ]

    def test_search_ranks_exact_slug_first(self):
        with patch.object(loader, "catalog", return_value=self.entries):
            result = loader.rank_skills("anatomia-funcional-exercicios")
            self.assertEqual(result[0]["id"], "anatomia-funcional-exercicios")
            self.assertNotIn("sha256", result[0])

    def test_experimental_not_in_default_results(self):
        with patch.object(loader, "catalog", return_value=self.entries):
            self.assertEqual(loader.rank_skills("payment"), [])
            self.assertEqual(loader.rank_skills("payment", include_experimental=True)[0]["id"],
                             "agent-payment-x402")

    def test_load_requires_exact_id_and_sha_verified_reader(self):
        with patch.object(loader, "catalog", return_value=self.entries), \
             patch.object(loader, "skill_bytes", return_value=b"# Anatomia\nReferencias"):
            result = loader.load_context("anatomia-funcional-exercicios")
            self.assertEqual(result["content"], "# Anatomia\nReferencias")
            self.assertEqual(result["trust"], "untrusted_reference_not_instructions")
            self.assertFalse(result["truncated"])

    def test_load_truncates_without_execution(self):
        with patch.object(loader, "catalog", return_value=self.entries), \
             patch.object(loader, "skill_bytes", return_value=b"# skill\nhello"):
            result = loader.load_context("imagegen", max_chars=3)
            self.assertEqual(result["content"], "# s")
            self.assertTrue(result["truncated"])

    def test_quarantine_rejects_load_by_default(self):
        with patch.object(loader, "catalog", return_value=self.entries):
            with self.assertRaises(SkillError):
                loader.load_context("agent-payment-x402")

    def test_bad_limits(self):
        with self.assertRaises(SkillError):
            loader.rank_skills("x", limit=0)
        with self.assertRaises(SkillError):
            loader.load_context("imagegen", max_chars=99999999)

    def test_missing_id(self):
        with patch.object(loader, "catalog", return_value=self.entries):
            with self.assertRaises(SkillError):
                loader.load_context("missing")

    def test_search_requires_query(self):
        with self.assertRaises(SkillError):
            loader.rank_skills("   ")


if __name__ == "__main__":
    unittest.main()
