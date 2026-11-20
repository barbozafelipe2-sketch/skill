"""Static-only intake gate for the original stage-33 artifact.

No extraction, imports, executable content, network access, or mutations.
A passing result is NOT a supply-chain signature nor production approval.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import sys
import unicodedata
import zipfile

MAX_FILES = 4000
MAX_ZIP_BYTES = 128 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 300 * 1024 * 1024
MAX_FILE_BYTES = 32 * 1024 * 1024
TEXT_BYTES_PER_FILE = 256 * 1024
READ_CHUNK = 128 * 1024
SOURCE_EXTENSIONS = ('.py', '.sql', '.js', '.ts', '.mjs', '.json', '.md')


def _digest(path: Path) -> str:
    sha = hashlib.sha256()
    with path.open('rb') as inp:
        for block in iter(lambda: inp.read(READ_CHUNK), b''):
            sha.update(block)
    return sha.hexdigest()


def inspect_stage33(path: str | Path) -> dict:
    path = Path(path)
    if not path.is_file():
        raise ValueError('not a local ZIP file')
    size = path.stat().st_size
    if not 0 < size <= MAX_ZIP_BYTES or not zipfile.is_zipfile(path):
        raise ValueError('ZIP missing or exceeds the compressed size limit')
    sha256 = _digest(path)
    matched = {key: [] for key in ('sqlite', 'publisher', 'revoke', 'worker', 'heartbeat', 'tests')}
    candidates = []
    total = 0
    names = set()
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        if len(infos) > MAX_FILES:
            raise ValueError('file count exceeds static audit limit')
        for item in infos:
            raw_name = item.filename
            normalized = raw_name.replace('\\', '/')
            p = PurePosixPath(normalized)
            logical = normalized.rstrip('/')
            mode = (item.external_attr >> 16) & 0o170000
            if (not raw_name or raw_name != normalized
                    or p.is_absolute() or '..' in p.parts
                    or str(p) != logical
                    or normalized != unicodedata.normalize('NFC', normalized)
                    or len(p.parts) == 0 or normalized.startswith('/')
                    or ':' in p.parts[0] or '\x00' in raw_name
                    or item.flag_bits & 1  # encrypted content cannot be audited
                    or (mode and mode not in (stat.S_IFREG, stat.S_IFDIR))
                    or (item.is_dir() and mode == stat.S_IFREG)
                    or (not item.is_dir() and mode == stat.S_IFDIR)):
                raise ValueError('unsafe or ambiguous ZIP entry')
            key = logical.casefold()
            if key in names:
                raise ValueError('ambiguous duplicate ZIP member')
            names.add(key)
            total += item.file_size
            if (total > MAX_UNCOMPRESSED_BYTES
                    or item.file_size > MAX_FILE_BYTES
                    or item.file_size < 0 or item.compress_size < 0):
                raise ValueError('ZIP exceeds uncompressed-size audit gate')
            if item.is_dir():
                continue
            is_source = p.suffix.lower() in SOURCE_EXTENSIONS
            if is_source:
                candidates.append(normalized)
            # Consume EVERY member to EOF (bounded memory) so ZipFile validates
            # the CRC of files, including tails >256 KiB and non-code assets.
            sample = bytearray()
            streamed = 0
            try:
                with archive.open(item) as stream:
                    while chunk := stream.read(READ_CHUNK):
                        streamed += len(chunk)
                        if streamed > MAX_FILE_BYTES or total > MAX_UNCOMPRESSED_BYTES:
                            raise ValueError('expanded member exceeds audit gate')
                        if is_source and len(sample) < TEXT_BYTES_PER_FILE:
                            sample.extend(chunk[:TEXT_BYTES_PER_FILE-len(sample)])
            except (zipfile.BadZipFile, RuntimeError, EOFError, OSError, NotImplementedError) as exc:
                raise ValueError('ZIP integrity verification failed') from exc
            if streamed != item.file_size:
                raise ValueError('ZIP member length mismatch')
            if is_source:
                body = sample.decode('utf-8', errors='replace').lower()
                for keyword in matched:
                    if keyword in body or keyword in normalized.lower():
                        matched[keyword].append(normalized)
    return {
        'sha256': sha256,
        'entries': len(infos),
        'total_uncompressed_bytes': total,
        'source_files': len(candidates),
        'matching_candidates': matched,
        'integrity': 'FULL_MEMBERS_CRC_CHECKED',
        'status': 'STATIC_INVENTORY_ONLY_NOT_INTEGRATED',
        'next_action': 'Verify supply-chain provenance and review exact schema, imports, workers and tests; integrate manually',
    }


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('usage: python check_stage33_zip.py PATH_TO_STAGE_33.zip', file=sys.stderr)
        raise SystemExit(2)
    try:
        result = inspect_stage33(sys.argv[1])
    except (ValueError, OSError, zipfile.BadZipFile) as exc:
        print(json.dumps({'error': str(exc), 'status': 'REJECTED'}, ensure_ascii=False, indent=2))
        raise SystemExit(1)
    print(json.dumps(result, ensure_ascii=False, indent=2))
