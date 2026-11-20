"""Bundle the canonical skills/ tree into a self-contained wheel.

The old 184-entry skill_library/skills snapshot is intentionally ignored.
No imported skill code, shell command, hook or network request is executed.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from setuptools import setup
from setuptools.command.build_py import build_py as BaseBuildPy

ROOT = Path(__file__).resolve().parent


class BuildCanonicalSkills(BaseBuildPy):
    def run(self):
        super().run()
        from skill_library.cli import catalog, validate_all

        entries = catalog()
        validate_all(entries)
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
