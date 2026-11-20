"""Signed-only manifest catalog; trust roots supplied by trusted host, not clients."""
import hashlib, json, sqlite3
from catalog import Catalog
from signed_package import verify, PackageError
from validate_manifest import validate

class SignedCatalog(Catalog):
    def __init__(self, path, trusted_keys):
        if not isinstance(trusted_keys, dict): raise ValueError('trusted keys required')
        self.trusted_keys=dict(trusted_keys)
        super().__init__(path)
        with self._db() as db:
            db.execute('''CREATE TABLE IF NOT EXISTS signed_provenance
                (skill_id TEXT NOT NULL, version TEXT NOT NULL, key_id TEXT NOT NULL,
                 signed_sha256 TEXT NOT NULL, PRIMARY KEY(skill_id,version),
                 FOREIGN KEY(skill_id,version) REFERENCES packages(skill_id,version))''')

    def install(self, *args, **kwargs):
        raise PermissionError('unsigned/legacy installation disabled; use install_signed')

    def install_signed(self, blob):
        metadata, contents=verify(blob, self.trusted_keys)
        if set(contents) != {'manifest.json'}:
            raise PackageError('v0.1 catalog only supports data-only manifest.json')
        try:
            manifest=json.loads(contents['manifest.json'].decode('utf-8'))
        except (UnicodeError, ValueError) as exc:
            raise PackageError('invalid manifest JSON') from exc
        if metadata['skill_id']!=manifest.get('skill_id') or metadata['version']!=manifest.get('version'):
            raise PackageError('package and manifest identity mismatch')
        errors=validate(manifest)
        if errors: raise PackageError('; '.join(errors))
        # Trust identity is taken from the verified signature, not caller-provided publisher metadata.
        import zipfile,io
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            key_id=json.loads(z.read('signature.json'))['key_id']
        digest=hashlib.sha256(blob).hexdigest()
        sid,ver=manifest['skill_id'],manifest['version']
        with self._db() as db:
            db.execute('BEGIN IMMEDIATE')
            old=db.execute('SELECT p.manifest,p.archive_sha,s.key_id,s.signed_sha256 FROM packages p LEFT JOIN signed_provenance s ON p.skill_id=s.skill_id AND p.version=s.version WHERE p.skill_id=? AND p.version=?',(sid,ver)).fetchone()
            if old:
                if old[1]!=digest or old[2]!=key_id or old[3]!=digest or json.loads(old[0])!=manifest:
                    raise PackageError('immutable signed version conflict')
                return 'unchanged'
            from registry import canonical
            db.execute('INSERT INTO packages VALUES (?,?,?,?)',(sid,ver,canonical(manifest).decode(),digest))
            db.execute('INSERT INTO signed_provenance VALUES (?,?,?,?)',(sid,ver,key_id,digest))
        return 'installed'

    def activate(self,realm,tenant,skill_id,version):
        with self._db() as db:
            row=db.execute('SELECT key_id FROM signed_provenance WHERE skill_id=? AND version=?',(skill_id,version)).fetchone()
        if not row or row[0] not in self.trusted_keys:
            raise PermissionError('package unsigned or signing key no longer trusted')
        return super().activate(realm,tenant,skill_id,version)

    def active_manifest(self,realm,tenant,skill_id):
        with self._db() as db:
            row=db.execute('''SELECT s.key_id FROM activations a JOIN signed_provenance s
                ON a.skill_id=s.skill_id AND a.version=s.version
                WHERE a.realm=? AND a.tenant=? AND a.skill_id=?''',(realm,tenant,skill_id)).fetchone()
        if not row or row[0] not in self.trusted_keys: return None
        return super().active_manifest(realm,tenant,skill_id)
