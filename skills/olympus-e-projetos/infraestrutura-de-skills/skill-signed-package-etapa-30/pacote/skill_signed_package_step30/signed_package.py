"""Signed, data-only skill bundle v0.1. No extraction or code execution."""
import base64
import hashlib
import io
import json
import re
import zipfile
from pathlib import PurePosixPath
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

MAX_FILES = 128
MAX_TOTAL = 8 * 1024 * 1024
MAX_SINGLE = 2 * 1024 * 1024
METADATA = 'package.json'
SIGNATURE = 'signature.json'

class PackageError(ValueError): pass

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode('utf-8')

def valid_path(name):
    p = PurePosixPath(name)
    return (isinstance(name,str) and bool(name) and '\\' not in name and not name.startswith('/')
            and all(part not in ('', '.', '..') for part in name.split('/'))
            and p.as_posix() == name and not name.endswith('/') and not re.search(r'[\x00-\x1f]',name))

def _validate_files(files):
    if not files or len(files)>MAX_FILES: raise PackageError('file count invalid')
    total=0
    for name,data in files.items():
        if not valid_path(name) or name in (METADATA,SIGNATURE): raise PackageError('unsafe or reserved path')
        if not isinstance(data,bytes) or len(data)>MAX_SINGLE: raise PackageError('invalid file content/size')
        total+=len(data)
    if total>MAX_TOTAL: raise PackageError('package too large')

def create(files, skill_id, version, key_id, private_key):
    _validate_files(files)
    if not all(isinstance(v,str) and v and len(v)<200 for v in (skill_id,version,key_id)):
        raise PackageError('invalid metadata')
    entries={name:{'sha256':hashlib.sha256(data).hexdigest(),'size':len(data)} for name,data in sorted(files.items())}
    metadata={'format':'olympus-skill-package-v1','skill_id':skill_id,'version':version,'files':entries}
    signed=canonical(metadata)
    signature={'algorithm':'Ed25519','key_id':key_id,'signature':base64.b64encode(private_key.sign(signed)).decode('ascii')}
    output=io.BytesIO()
    with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for name,data in sorted(files.items()): z.writestr(name,data)
        z.writestr(METADATA,signed)
        z.writestr(SIGNATURE,canonical(signature))
    return output.getvalue()

def verify(blob, trusted_keys, expected_skill_id=None, expected_version=None):
    if len(blob)>MAX_TOTAL*2: raise PackageError('archive too large')
    try:
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            infos=z.infolist()
            names=[i.filename for i in infos]
            if len(names)>MAX_FILES+2 or len(set(names))!=len(names): raise PackageError('duplicate/too many entries')
            if METADATA not in names or SIGNATURE not in names: raise PackageError('missing signature/manifest')
            if any(not valid_path(n) for n in names): raise PackageError('unsafe path')
            if any(i.is_dir() or (i.external_attr>>16)&0o170000 == 0o120000 for i in infos):
                raise PackageError('directories/symlinks forbidden')
            if any(i.file_size>MAX_SINGLE or i.compress_size>MAX_TOTAL*2 for i in infos): raise PackageError('entry too large')
            if sum(i.file_size for i in infos)>MAX_TOTAL: raise PackageError('expanded archive too large')
            meta_raw=z.read(METADATA); sig_raw=z.read(SIGNATURE)
            metadata=json.loads(meta_raw); sig=json.loads(sig_raw)
            if canonical(metadata)!=meta_raw or canonical(sig)!=sig_raw: raise PackageError('noncanonical metadata')
            if metadata.get('format')!='olympus-skill-package-v1' or not isinstance(metadata.get('files'),dict): raise PackageError('invalid format')
            if expected_skill_id is not None and metadata.get('skill_id')!=expected_skill_id: raise PackageError('skill mismatch')
            if expected_version is not None and metadata.get('version')!=expected_version: raise PackageError('version mismatch')
            if sig.get('algorithm')!='Ed25519' or sig.get('key_id') not in trusted_keys: raise PackageError('untrusted signing key')
            try:
                trusted_keys[sig['key_id']].verify(base64.b64decode(sig['signature'],validate=True),meta_raw)
            except (InvalidSignature,ValueError,TypeError,KeyError) as e: raise PackageError('invalid signature') from e
            files=metadata['files']
            if set(files)!=(set(names)-{METADATA,SIGNATURE}): raise PackageError('unexpected/missing files')
            _validate_files({name:b'' for name in files})
            contents={}
            for name,info in files.items():
                if not isinstance(info,dict): raise PackageError('invalid file entry')
                data=z.read(name)
                if info!={'sha256':hashlib.sha256(data).hexdigest(),'size':len(data)}: raise PackageError('file digest mismatch')
                contents[name]=data
            return metadata,contents
    except (zipfile.BadZipFile,EOFError,UnicodeDecodeError,json.JSONDecodeError,KeyError) as e:
        raise PackageError('invalid archive') from e
