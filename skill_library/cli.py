"""Safe, offline-first CLI to list, verify, and install SKILL.md files.

No remote code execution, network requests, post-install hooks, or auto-install.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from importlib.resources import files
from pathlib import Path

ID = re.compile(r"^[a-z][a-z0-9-]{1,80}$")
ALLOWED_STATUS = {"documented", "tested", "experimental"}


class SkillError(Exception):
    pass


def resources():
    return files("skill_library")


def catalog():
    data = json.loads(resources().joinpath("catalog.json").read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("skills"), list):
        raise SkillError("Invalid catalog schema")
    return data["skills"]


def skill_bytes(entry):
    slug = entry.get("id")
    if not isinstance(slug, str) or not ID.fullmatch(slug):
        raise SkillError(f"Invalid skill id: {slug!r}")
    if entry.get("status") not in ALLOWED_STATUS:
        raise SkillError(f"Invalid status for {slug}")
    if entry.get("kind") != "skill":
        raise SkillError(f"Non-installable entry: {slug}")
    data = resources().joinpath("skills", slug, "SKILL.md").read_bytes()
    if len(data) < 50 or len(data) > 3_000_000:
        raise SkillError(f"Invalid skill size: {slug}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != entry.get("sha256"):
        raise SkillError(f"Integrity mismatch: {slug}")
    text = data.decode("utf-8-sig")
    if not text.startswith("---\n") or f"name: {slug}\n" not in text.split("---", 2)[1]:
        raise SkillError(f"Missing SKILL.md frontmatter: {slug}")
    return data


def validate_all(skills):
    ids = set()
    for entry in skills:
        if entry.get("id") in ids:
            raise SkillError(f"Duplicate skill: {entry['id']}")
        ids.add(entry.get("id"))
        skill_bytes(entry)
    return len(ids)


def _target(path):
    folder = Path(path).expanduser()
    if folder.is_symlink():
        raise SkillError("Target root may not be a symlink")
    folder.mkdir(parents=True, exist_ok=True)
    return folder.resolve(strict=True)


def install(entry, root, replace=False):
    data = skill_bytes(entry)
    slug = entry["id"]
    dest_dir = root / slug
    if dest_dir.is_symlink():
        raise SkillError(f"Refusing symlink directory: {slug}")
    if dest_dir.exists() and not dest_dir.is_dir():
        raise SkillError(f"Destination is not a directory: {slug}")
    dest_dir.mkdir(exist_ok=True)
    dest = dest_dir / "SKILL.md"
    marker = dest_dir / ".olyskill.json"
    if dest.is_symlink() or marker.is_symlink():
        raise SkillError(f"Refusing symlink file: {slug}")
    if dest.exists():
        if dest.read_bytes() == data:
            return "unchanged"
        if not replace:
            raise SkillError(f"Skill already exists and differs: {slug} (use --replace)")
        if not marker.is_file():
            raise SkillError(f"Refusing to overwrite unmanaged skill: {slug}")
        old = json.loads(marker.read_text(encoding="utf-8"))
        if old.get("id") != slug or old.get("sha256") != hashlib.sha256(dest.read_bytes()).hexdigest():
            raise SkillError(f"Refusing to overwrite edited/unmanaged skill: {slug}")
    elif marker.exists():
        raise SkillError(f"Orphaned installation marker: {slug}")
    def write_atomic(path, content):
        fd, tmp = tempfile.mkstemp(prefix=".olyskill-", dir=str(dest_dir))
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(content)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    # Write content first: a crash leaves an unmanaged file, never a trusted marker.
    write_atomic(dest, data)
    write_atomic(marker, (json.dumps({"id": slug, "sha256": hashlib.sha256(data).hexdigest()}, sort_keys=True) + "\n").encode())
    return "installed"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="olyskill", description="Biblioteca offline de skills do Olympus")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    search = sub.add_parser("search")
    search.add_argument("query")
    sub.add_parser("verify")
    show = sub.add_parser("show")
    show.add_argument("id")
    ins = sub.add_parser("install")
    ins.add_argument("id", help="skill id ou 'all'")
    ins.add_argument("--target", default="~/.agents/skills", help="pasta local das skills")
    ins.add_argument("--replace", action="store_true", help="atualiza somente skills geridas, não editadas")
    ins.add_argument("--include-experimental", action="store_true")
    ins.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    try:
        skills = catalog()
        if args.command == "verify":
            print(f"Verified {validate_all(skills)} skills")
            return 0
        if args.command == "list":
            for s in skills:
                print(f"{s['id']:<46} {s['status']:<13} {s['title']}")
            return 0
        if args.command == "search":
            for s in skills:
                haystack = " ".join([s.get("id", ""), s.get("title", ""), s.get("description", "")]).lower()
                if args.query.lower() in haystack:
                    print(f"{s['id']}: {s['title']} ({s['status']})")
            return 0
        selected = [s for s in skills if s.get("id") == args.id]
        if args.command == "show":
            if not selected:
                raise SkillError(f"Unknown skill: {args.id}")
            s = selected[0]
            skill_bytes(s)
            print(json.dumps({k:v for k,v in s.items() if k != "sha256"}, indent=2, ensure_ascii=False))
            return 0
        if args.id == "all":
            selected = skills
        if not selected:
            raise SkillError(f"Unknown skill: {args.id}")
        # Prevalidate selection before changing anything.
        for s in selected:
            skill_bytes(s)
            if s["status"] == "experimental" and not args.include_experimental:
                if args.id != "all":
                    raise SkillError("Experimental skill requires --include-experimental")
        eligible = [s for s in selected if s["status"] != "experimental" or args.include_experimental]
        if args.dry_run:
            for s in eligible:
                print(f"would install {s['id']} -> {Path(args.target).expanduser() / s['id']}")
            return 0
        root = _target(args.target)
        errors = 0
        for s in eligible:
            try:
                print(f"{s['id']}: {install(s, root, replace=args.replace)}")
            except SkillError as e:
                errors += 1
                print(f"ERROR {e}", file=sys.stderr)
        return 1 if errors else 0
    except (SkillError, OSError, ValueError, KeyError, UnicodeError) as e:
        print(f"ERROR {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
