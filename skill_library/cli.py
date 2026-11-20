"""Offline-first Olympus skill installer backed by the canonical root catalog.

Source checkout and installed wheel use the same 391-entry catalog.  The wheel
contains a build-time SHA-256 manifest. No skill code is ever executed here.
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
QUARANTINED = {"agent-payment-x402", "cloud-sync"}
MAX_SKILL_BYTES = 3_000_000
MAX_ASSET_BYTES = 5_000_000


class SkillError(Exception):
    pass


def resources():
    return files("skill_library")


def data_root():
    """Use the packaged snapshot, otherwise the canonical checkout root."""
    pkg = Path(str(resources()))
    if (pkg / "catalogo.json").is_file():
        return pkg
    root = Path(__file__).resolve().parent.parent
    if (root / "catalogo.json").is_file() and (root / "skills").is_dir():
        return root
    raise SkillError("Canonical skill catalog not found")


def _validate_path(entry):
    slug = entry.get("id")
    path = entry.get("path")
    if not isinstance(slug, str) or not ID.fullmatch(slug):
        raise SkillError(f"Invalid skill id: {slug!r}")
    if not isinstance(path, str) or "\\" in path:
        raise SkillError(f"Invalid path for {slug}")
    parts = path.split("/")
    if len(parts) != 4 or parts[0] != "skills" or parts[-1] != slug:
        raise SkillError(f"Noncanonical path for {slug}: {path}")
    if any(not ID.fullmatch(part) for part in parts[1:]):
        raise SkillError(f"Unsafe skill path: {path}")
    if entry.get("status") not in ALLOWED_STATUS or entry.get("kind") != "skill":
        raise SkillError(f"Invalid status or kind for {slug}")
    return parts


def _skill_dir(entry):
    parts = _validate_path(entry)
    root = data_root()
    folder = root.joinpath(*parts)
    if not folder.is_dir() or folder.is_symlink():
        raise SkillError(f"Missing/unsafe skill directory: {entry['id']}")
    return folder


def catalog():
    root = data_root()
    canonical = json.loads((root / "catalogo.json").read_text(encoding="utf-8"))
    if not isinstance(canonical, list):
        raise SkillError("Canonical catalog must be a list")
    if (root / "catalog.json").is_file():
        # Wheel manifest, generated from the canonical catalog at build time.
        manifest = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
        if manifest.get("schema_version") != 1 or not isinstance(manifest.get("skills"), list):
            raise SkillError("Invalid packaged catalog schema")
        entries = manifest["skills"]
        if len(entries) != len(canonical):
            raise SkillError("Packaged catalog count differs from canonical catalog")
        for original, entry in zip(canonical, entries):
            if entry.get("id") != original.get("name") or entry.get("path") != original.get("path"):
                raise SkillError("Packaged catalog order/content differs from canonical catalog")
        return entries
    entries = []
    for original in canonical:
        slug = original.get("name")
        path = original.get("path")
        entry = {
            "id": slug, "title": original.get("title") or slug,
            "description": original.get("title") or slug,
            "category": original.get("category"),
            "subcategory": original.get("subcategory"),
            "source": original.get("source"),
            "path": path, "kind": "skill",
            "status": "experimental" if slug in QUARANTINED else "documented",
            "visibility": "internal",
        }
        parts = _validate_path(entry)
        source = root.joinpath(*parts, "SKILL.md")
        if not source.is_file() or source.is_symlink():
            raise SkillError(f"Missing/unsafe SKILL.md: {slug}")
        entry["sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()
        entries.append(entry)
    return entries


def skill_bytes(entry):
    path = _skill_dir(entry) / "SKILL.md"
    if path.is_symlink() or not path.is_file():
        raise SkillError(f"Missing/unsafe SKILL.md: {entry['id']}")
    data = path.read_bytes()
    if not 50 <= len(data) <= MAX_SKILL_BYTES:
        raise SkillError(f"Invalid skill size: {entry['id']}")
    if hashlib.sha256(data).hexdigest() != entry.get("sha256"):
        raise SkillError(f"Integrity mismatch: {entry['id']}")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise SkillError(f"Non-UTF-8 SKILL.md: {entry['id']}") from exc
    if not text.lstrip().startswith(("#", "---")):
        raise SkillError(f"Invalid Markdown skill: {entry['id']}")
    return data


def assets(entry):
    """Collect inert auxiliary files. Never follow symlinks or execute scripts."""
    folder = _skill_dir(entry)
    result = {}
    for path in sorted(folder.rglob("*")):
        if path.is_symlink():
            raise SkillError(f"Symlink in skill assets: {entry['id']}")
        if not path.is_file():
            continue
        rel = path.relative_to(folder).as_posix()
        if rel == "SKILL.md":
            continue
        if any(part.startswith(".") for part in path.relative_to(folder).parts):
            raise SkillError(f"Hidden asset not allowed: {rel}")
        data = path.read_bytes()
        if len(data) > MAX_ASSET_BYTES:
            raise SkillError(f"Oversized asset: {rel}")
        result[rel] = data
    return result


def validate_all(skills):
    ids, paths = set(), set()
    for entry in skills:
        slug = entry.get("id")
        path = entry.get("path")
        if slug in ids or path in paths:
            raise SkillError(f"Duplicate skill id/path: {slug}")
        ids.add(slug)
        paths.add(path)
        skill_bytes(entry)
        assets(entry)
    root = data_root() / "skills"
    actual = {p.parent.relative_to(data_root()).as_posix() for p in root.rglob("SKILL.md") if "/templates/" not in p.as_posix()}
    if actual != paths:
        raise SkillError(f"Catalog mismatch: missing={len(actual-paths)}, dangling={len(paths-actual)}")
    return len(ids)


def _target(path):
    folder = Path(path).expanduser()
    if folder.is_symlink():
        raise SkillError("Target root may not be a symlink")
    folder.mkdir(parents=True, exist_ok=True)
    return folder.resolve(strict=True)


def _managed_files(marker):
    files_map = marker.get("files")
    if isinstance(files_map, dict):
        return files_map
    return {"SKILL.md": marker.get("sha256")}


def _safe_dest(folder, relative):
    parts = relative.split("/")
    if any(not p or p in {".", ".."} for p in parts):
        raise SkillError(f"Unsafe relative asset path: {relative}")
    current = folder
    for part in parts[:-1]:
        current = current / part
        if current.is_symlink():
            raise SkillError(f"Symlink directory in destination: {relative}")
        if current.exists() and not current.is_dir():
            raise SkillError(f"Non-directory asset parent: {relative}")
    dest = folder.joinpath(*parts)
    if dest.is_symlink() or (dest.exists() and not dest.is_file()):
        raise SkillError(f"Unsafe existing destination: {relative}")
    return dest


def install(entry, root, replace=False):
    data = skill_bytes(entry)
    slug = entry["id"]
    contents = {"SKILL.md": data, **(assets(entry) if "path" in entry else {})}
    dest_dir = root / slug
    if dest_dir.is_symlink() or (dest_dir.exists() and not dest_dir.is_dir()):
        raise SkillError(f"Unsafe destination directory: {slug}")
    marker = dest_dir / ".olyskill.json"
    if marker.is_symlink():
        raise SkillError(f"Unsafe marker: {slug}")
    previous = None
    if marker.exists():
        previous = json.loads(marker.read_text(encoding="utf-8"))
        if previous.get("id") != slug:
            raise SkillError(f"Foreign install marker: {slug}")
        for rel, expected in _managed_files(previous).items():
            file = _safe_dest(dest_dir, rel)
            if not file.is_file() or hashlib.sha256(file.read_bytes()).hexdigest() != expected:
                raise SkillError(f"Edited managed file: {slug}/{rel}")
    target_paths = {rel: _safe_dest(dest_dir, rel) for rel in contents}
    changed = [rel for rel, dest in target_paths.items()
               if not dest.exists() or dest.read_bytes() != contents[rel]]
    if not changed:
        return "unchanged"
    if previous is None and any(dest.exists() for dest in target_paths.values()):
        raise SkillError(f"Refusing to overwrite unmanaged skill: {slug}")
    if previous is not None and not replace:
        raise SkillError(f"Skill already exists and differs: {slug} (use --replace)")
    if previous is not None:
        managed = _managed_files(previous)
        if any(rel not in managed and target_paths[rel].exists() for rel in changed):
            raise SkillError(f"Refusing to overwrite new unmanaged asset: {slug}")
    dest_dir.mkdir(exist_ok=True)
    def write_atomic(path, content):
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=".olyskill-", dir=str(path.parent))
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(content)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    for rel in changed:
        write_atomic(target_paths[rel], contents[rel])
    # Marker goes last; a crash never falsely marks a partial install as trusted.
    hashes = {rel: hashlib.sha256(blob).hexdigest() for rel, blob in contents.items()}
    write_atomic(marker, (json.dumps({"id": slug, "sha256": hashes["SKILL.md"],
                                     "files": hashes}, sort_keys=True) + "\n").encode())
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
    ins.add_argument("--target", default="~/.agents/skills")
    ins.add_argument("--replace", action="store_true")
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
            print(json.dumps({k: v for k, v in s.items() if k != "sha256"}, indent=2, ensure_ascii=False))
            return 0
        if args.id == "all":
            selected = skills
        if not selected:
            raise SkillError(f"Unknown skill: {args.id}")
        for s in selected:
            skill_bytes(s)
            assets(s)
            if s["status"] == "experimental" and not args.include_experimental and args.id != "all":
                raise SkillError("Quarantined skill requires --include-experimental")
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
            except SkillError as exc:
                errors += 1
                print(f"ERROR {exc}", file=sys.stderr)
        return 1 if errors else 0
    except (SkillError, OSError, ValueError, KeyError, UnicodeError) as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
