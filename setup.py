"""Bundle the canonical skills/ tree into a self-contained wheel.

The old 184-entry skill_library/skills snapshot is intentionally ignored.
No imported skill code, shell command, hook or network request is executed.
"""
from __future__ import annotations

import json
import shutil
from runpy import run_path
from pathlib import Path

from setuptools import setup
from setuptools.command.build_py import build_py as BaseBuildPy

ROOT = Path(__file__).resolve().parent


class BuildCanonicalSkills(BaseBuildPy):
    def run(self):
        super().run()
        # Isolated PEP 517 builds cannot import the source package reliably.
        # Build the immutable manifest directly from the canonical source files.
        import hashlib
        rules = run_path(str(ROOT / "skill_library" / "_catalog_paths.py"))
        valid_id = rules["valid_id"]
        valid_parts = rules["valid_parts"]

        records = json.loads((ROOT / "catalogo.json").read_text(encoding="utf-8"))
        if not isinstance(records, list):
            raise RuntimeError("Canonical catalog must be a list")
        entries = []
        seen_ids, seen_paths = set(), set()
        for original in records:
            slug, path = original.get("name"), original.get("path")
            if not valid_id(slug):
                raise RuntimeError(f"Invalid skill id: {slug}")
            if not isinstance(path, str) or "\\" in path:
                raise RuntimeError(f"Invalid skill path: {path}")
            parts = path.split("/")
            if not valid_parts(parts, slug):
                raise RuntimeError(f"Unsafe skill path: {path}")
            if slug in seen_ids or path in seen_paths:
                raise RuntimeError(f"Duplicate skill: {slug}")
            seen_ids.add(slug)
            seen_paths.add(path)
            md = ROOT.joinpath(*parts, "SKILL.md")
            if not md.is_file() or md.is_symlink():
                raise RuntimeError(f"Missing/unsafe SKILL.md: {slug}")
            data = md.read_bytes()
            if not 50 <= len(data) <= 3_000_000:
                raise RuntimeError(f"Invalid SKILL.md size: {slug}")
            entries.append({
                "id": slug, "title": original.get("title") or slug,
                "description": original.get("title") or slug,
                "category": original.get("category"), "subcategory": original.get("subcategory"),
                "source": original.get("source"), "path": path,
                "kind": "skill", "visibility": "internal",
                "status": "experimental" if slug in {"agent-payment-x402", "cloud-sync"} else "documented",
                "sha256": hashlib.sha256(data).hexdigest(),
            })
        actual = {p.parent.relative_to(ROOT).as_posix()
                  for p in (ROOT / "skills").rglob("SKILL.md")
                  if "/templates/" not in p.as_posix()}
        if actual != seen_paths:
            raise RuntimeError(
                f"Canonical catalog does not match skill files: "
                f"unlisted={sorted(actual - seen_paths)}, missing={sorted(seen_paths - actual)}"
            )
        dst = Path(self.build_lib) / "skill_library"
        dst.mkdir(parents=True, exist_ok=True)
        skills_dest = dst / "skills"
        if skills_dest.exists():
            shutil.rmtree(skills_dest)
        for node in (ROOT / "skills").rglob("*"):
            if node.is_symlink():
                raise RuntimeError(f"Symlink in canonical skills: {node}")
        shutil.copytree(ROOT / "skills", skills_dest)
        shutil.copy2(ROOT / "catalogo.json", dst / "catalogo.json")
        (dst / "catalog.json").write_text(
            json.dumps({"schema_version": 1, "skills": entries},
                       ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def get_outputs(self, include_bytecode=1):
        output = set(p for p in super().get_outputs(include_bytecode) if Path(p).exists())
        target = Path(self.build_lib) / "skill_library"
        if target.is_dir():
            output.update(str(p) for p in target.rglob("*") if p.is_file())
        return sorted(output)


setup(cmdclass={"build_py": BuildCanonicalSkills})
