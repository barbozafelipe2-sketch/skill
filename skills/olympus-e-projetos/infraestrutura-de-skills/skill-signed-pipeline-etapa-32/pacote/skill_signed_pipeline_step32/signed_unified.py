"""Signed data-only manifest provenance enforced at unified enqueue and claim.
Host provisions trusted public keys; local modules remain separately allowlisted.
"""
import hashlib, json
from unified_store import UnifiedStore, ActivationMismatch
from unified_worker import UnifiedWorker
from signed_package import verify, PackageError
from validate_manifest import validate
from durable_store import canonical_hash

class SignedUnifiedStore(UnifiedStore):
    def __init__(self,path,trusted_keys):
        super().__init__(path)
        self.trusted_keys=dict(trusted_keys)
        self.db.execute('''CREATE TABLE IF NOT EXISTS unified_signed_provenance (
            skill_id TEXT NOT NULL, version TEXT NOT NULL, key_id TEXT NOT NULL,
            archive_sha TEXT NOT NULL, PRIMARY KEY(skill_id,version),
            FOREIGN KEY(skill_id,version) REFERENCES unified_packages(skill_id,version))''')

    def install(self,*args,**kwargs):
        raise PermissionError('unsigned installation forbidden')

    def install_signed(self,blob):
        metadata,files=verify(blob,self.trusted_keys)
        if set(files)!={'manifest.json'}: raise PackageError('only signed manifest data permitted')
        manifest=json.loads(files['manifest.json'])
        if manifest.get('skill_id')!=metadata['skill_id'] or manifest.get('version')!=metadata['version']:
            raise PackageError('identity mismatch')
        errors=validate(manifest)
        if errors: raise PackageError('; '.join(errors))
        import io,zipfile
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            key_id=json.loads(z.read('signature.json'))['key_id']
        sid,version=metadata['skill_id'],metadata['version']
        digest=canonical_hash(manifest)
        archive_sha=hashlib.sha256(blob).hexdigest()
        db=self.db
        db.execute('BEGIN IMMEDIATE')
        try:
            old=db.execute('SELECT manifest_sha256 FROM unified_packages WHERE skill_id=? AND version=?',(sid,version)).fetchone()
            provenance=db.execute('SELECT key_id,archive_sha FROM unified_signed_provenance WHERE skill_id=? AND version=?',(sid,version)).fetchone()
            if old:
                if old[0]!=digest or provenance!=(key_id,archive_sha):raise PackageError('immutable signed version conflict')
                result='unchanged'
            else:
                db.execute('INSERT INTO unified_packages VALUES(?,?,?)',(sid,version,digest))
                db.execute('INSERT INTO unified_signed_provenance VALUES(?,?,?,?)',(sid,version,key_id,archive_sha))
                result='installed'
            db.execute('COMMIT')
            return manifest,result
        except BaseException:
            db.execute('ROLLBACK');raise

    def trusted(self,skill_id,version):
        row=self.db.execute('SELECT key_id FROM unified_signed_provenance WHERE skill_id=? AND version=?',(skill_id,version)).fetchone()
        return bool(row and row[0] in self.trusted_keys)

    def activate(self,realm,tenant,skill_id,version):
        if not self.trusted(skill_id,version):raise PermissionError('untrusted signed version')
        return super().activate(realm,tenant,skill_id,version)

    def enqueue(self,plan,request_payload,max_attempts=3,now=None):
        if not self.trusted(plan['skill_id'],plan['version']):raise PermissionError('untrusted signed version')
        return super().enqueue(plan,request_payload,max_attempts=max_attempts,now=now)

class SignedUnifiedWorker(UnifiedWorker):
    def claim(self,worker,ttl=30,now=None):
        # Fail closed for all pending work if a publisher is no longer trusted.
        # This check is intentionally repeated before executing a claimed operation.
        claimed=super().claim(worker,ttl=ttl,now=now)
        if claimed:
            op,epoch=claimed
            plan=json.loads(self.store.db.execute('SELECT plan_json FROM operations WHERE id=?',(op,)).fetchone()[0])
            if not self.store.trusted(plan['skill_id'],plan['version']):
                try:self.store.fail(op,worker,epoch,'signing key revoked',backoff=0,now=now)
                except Exception:pass
                return None
        return claimed

    def work_once(self,worker,ttl=30,now=None):
        return super().work_once(worker,ttl=ttl,now=now)
