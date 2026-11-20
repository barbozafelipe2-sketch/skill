"""Read-only SHA-256 comparison with the immutable Stage 33 source archive."""
from pathlib import Path
import hashlib
import sys
import zipfile

ROOT=Path(__file__).resolve().parent.parent
SOURCE=ROOT/'ORIGINAL_ETAPA_33_PRESERVADO.zip'
EXPECTED_SHA='28c1a0d90cd647a0da091578f1d3a13dec7c35ec0d8c88f81d8259e60672e076'


def run():
    if not SOURCE.is_file() or hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=EXPECTED_SHA:
        raise SystemExit('BLOCK: original source bytes/hash differ')
    n=0
    with zipfile.ZipFile(SOURCE) as z:
        for info in z.infolist():
            if info.is_dir():continue
            if not info.filename.startswith('skill_trust_step33/'):
                raise SystemExit('BLOCK: unexpected archive path')
            path=ROOT/info.filename
            if not path.is_file() or hashlib.sha256(path.read_bytes()).digest()!=hashlib.sha256(z.read(info)).digest():
                raise SystemExit('BLOCK: original file changed: '+info.filename)
            n+=1
        if z.testzip():raise SystemExit('BLOCK: ZIP CRC failed')
    if n!=91:raise SystemExit('BLOCK: expected 91 original source files, found '+str(n))
    print('PASS: stage33 source SHA256 + CRC + 91/91 byte-for-byte files preserved')

if __name__=='__main__':run()
