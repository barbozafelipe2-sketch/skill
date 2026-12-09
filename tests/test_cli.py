import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from skill_library import cli


class CliTests(unittest.TestCase):
    def test_canonical_catalog_is_complete(self):
        root = cli.data_root()
        canonical = json.loads((root / "catalogo.json").read_text(encoding="utf-8"))
        entries = cli.catalog()
        self.assertEqual(len(entries), len(canonical))
        self.assertEqual({s["id"] for s in entries}, {s["name"] for s in canonical})
        self.assertEqual({s["path"] for s in entries}, {s["path"] for s in canonical})
        self.assertGreaterEqual(len(entries), 391)

    def test_catalog_accepts_legacy_ids_without_renaming(self):
        for slug in ("public_model_facts", "study_sessions_from_source_material",
                     "3d-virtual-tour", "3d-sky-background",
                     "3d-high-resolution-textures", "3d-high-poly-models"):
            with self.subTest(slug=slug):
                self.assertEqual(cli._validate_path({
                    "id": slug, "path": f"skills/example/example/{slug}",
                    "status": "documented", "kind": "skill",
                })[-1], slug)

    def test_legacy_exception_does_not_relax_path_validation(self):
        slug = "public_model_facts"
        for path in (f"skills/../example/{slug}", f"skills/{slug}/example/{slug}",
                     f"skills/example/example/{slug}/extra", f"skills/example/example/{slug}\\x",
                     f"/skills/example/example/{slug}", "skills/example/example/other"):
            with self.subTest(path=path), self.assertRaises(cli.SkillError):
                cli._validate_path({"id": slug, "path": path,
                                    "status": "documented", "kind": "skill"})
        with self.assertRaises(cli.SkillError):
            cli._validate_path({"id": "other_legacy", "path": "skills/example/example/other_legacy",
                                "status": "documented", "kind": "skill"})

    def test_verify_all_canonical(self):
        self.assertEqual(cli.validate_all(cli.catalog()), len(cli.catalog()))

    def test_quarantined_entries_stay_experimental(self):
        flagged = {s["id"]: s["status"] for s in cli.catalog()}
        self.assertEqual(flagged["agent-payment-x402"], "experimental")

    def test_validate_all_empty(self):
        # Catalog-vs-disk mismatch must be detected, rather than silently accepting empty.
        with self.assertRaises(cli.SkillError):
            cli.validate_all([])

    def test_install_rejects_symlink_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "foo").symlink_to(d)
            entry = {"id": "foo", "status": "documented", "kind": "skill"}
            with patch("skill_library.cli.skill_bytes", return_value=b"foo"):
                with self.assertRaises(cli.SkillError):
                    cli.install(entry, d)

    def test_install_refuses_unmanaged_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "foo").mkdir()
            (d / "foo" / "SKILL.md").write_text("personal edits")
            entry = {"id": "foo", "status": "documented", "kind": "skill"}
            with patch("skill_library.cli.skill_bytes", return_value=b"new"):
                with self.assertRaises(cli.SkillError):
                    cli.install(entry, d, replace=True)

    def test_install_and_idempotence(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry = {"id": "foo", "status": "documented", "kind": "skill"}
            with patch("skill_library.cli.skill_bytes", return_value=b"---\nname: foo\n---\nhello"):
                d = Path(tmp)
                self.assertEqual(cli.install(entry, d), "installed")
                self.assertEqual(cli.install(entry, d), "unchanged")
                self.assertTrue((d / "foo" / ".olyskill.json").exists())

    def test_install_auxiliary_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry = {"id": "foo", "status": "documented", "kind": "skill", "path": "skills/example/example/foo"}
            with patch("skill_library.cli.skill_bytes", return_value=b"# Skill\nContent"):
                with patch("skill_library.cli.assets", return_value={"references/guide.md": b"guide"}):
                    d = Path(tmp)
                    self.assertEqual(cli.install(entry, d), "installed")
                    self.assertEqual((d / "foo" / "references" / "guide.md").read_bytes(), b"guide")
                    self.assertEqual(cli.install(entry, d), "unchanged")

    def test_install_detects_local_asset_edits(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry = {"id": "foo", "status": "documented", "kind": "skill", "path": "skills/example/example/foo"}
            with patch("skill_library.cli.skill_bytes", return_value=b"# Skill\nContent"):
                with patch("skill_library.cli.assets", return_value={"references/guide.md": b"guide"}):
                    d = Path(tmp)
                    cli.install(entry, d)
                    (d / "foo" / "references" / "guide.md").write_bytes(b"edited")
                    with self.assertRaises(cli.SkillError):
                        cli.install(entry, d, replace=True)

    def test_dry_run_does_not_create_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notcreated"
            with patch("skill_library.cli.catalog", return_value=[
                {"id": "foo", "status": "documented", "kind": "skill"}
            ]), patch("skill_library.cli.skill_bytes", return_value=b"ok"), \
                    patch("skill_library.cli.assets", return_value={}):
                self.assertEqual(cli.main(["install", "all", "--target", str(path), "--dry-run"]), 0)
                self.assertFalse(path.exists())

    def test_unknown_skill_fails(self):
        self.assertEqual(cli.main(["show", "does-not-exist"]), 1)


if __name__ == "__main__":
    unittest.main()
