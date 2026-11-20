"""Local trusted-publisher catalog: hash-pinned ZIP installation and tenant activation."""
import hashlib, io, json, sqlite3, zipfile, time, uuid
from contextlib import contextmanager
from pathlib import Path
from registry import canonical, digest, resolve, verify_lock
from validate_manifest import validate

MAX_ARCHIVE=2_000_000

def pack(manifest):
    errors=validate(manifest)
    if errors: raise ValueError('; '.join(errors))
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr('manifest.json',canonical(manifest))
    return out.getvalue()

def unpack(blob,expected_sha256):
    if len(blob)>MAX_ARCHIVE: raise ValueError('archive too large')
    if hashlib.sha256(blob).hexdigest()!=expected_sha256: raise ValueError('untrusted archive digest')
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        names=z.namelist()
        if names!=['manifest.json']:raise ValueError('unexpected archive entries')
        info=z.getinfo('manifest.json')
        if info.file_size>MAX_ARCHIVE:raise ValueError('uncompressed size too large')
        manifest=json.loads(z.read(info).decode('utf-8'))
    errors=validate(manifest)
    if errors:raise ValueError('; '.join(errors))
    return manifest

class Catalog:
    def __init__(self,path):
        self.path=str(path)
        with self._db() as db:
            db.executescript('''
            CREATE TABLE IF NOT EXISTS packages(skill_id TEXT NOT NULL,version TEXT NOT NULL,manifest TEXT NOT NULL,archive_sha TEXT NOT NULL,PRIMARY KEY(skill_id,version));
            CREATE TABLE IF NOT EXISTS execution_leases(realm TEXT NOT NULL,tenant TEXT NOT NULL,skill_id TEXT NOT NULL,operation_id TEXT NOT NULL, token TEXT, expires_at REAL, PRIMARY KEY(operation_id));
            CREATE TABLE IF NOT EXISTS activations(realm TEXT NOT NULL,tenant TEXT NOT NULL,skill_id TEXT NOT NULL,version TEXT NOT NULL,PRIMARY KEY(realm,tenant,skill_id),FOREIGN KEY(skill_id,version) REFERENCES packages(skill_id,version));
            ''')
        with self._db() as db:
            cols={r[1] for r in db.execute('PRAGMA table_info(execution_leases)')}
            if 'token' not in cols: db.execute('ALTER TABLE execution_leases ADD COLUMN token TEXT')
            if 'expires_at' not in cols: db.execute('ALTER TABLE execution_leases ADD COLUMN expires_at REAL')
    @contextmanager
    def _db(self):
        db=sqlite3.connect(self.path,timeout=10,isolation_level=None)
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('PRAGMA busy_timeout=10000')
        try:
            yield db
            db.commit()
        except:
            db.rollback()
            raise
        finally:
            db.close()
    def install(self,blob,expected_sha256):
        manifest=unpack(blob,expected_sha256)
        sid,ver=manifest['skill_id'],manifest['version']
        with self._db() as db:
            db.execute('BEGIN IMMEDIATE')
            existing=db.execute('SELECT manifest,archive_sha FROM packages WHERE skill_id=? AND version=?',(sid,ver)).fetchone()
            if existing:
                if json.loads(existing[0])!=manifest or existing[1]!=expected_sha256:raise ValueError('immutable version conflict')
                return 'unchanged'
            db.execute('INSERT INTO packages VALUES(?,?,?,?)',(sid,ver,canonical(manifest).decode(),expected_sha256))
        return 'installed'
    def records(self,db):
        return {(r[0],r[1]):json.loads(r[2]) for r in db.execute('SELECT skill_id,version,manifest FROM packages')}
    def activate(self,realm,tenant,skill_id,version):
        if realm not in ('personal','commercial') or not tenant:raise ValueError('invalid scope')
        with self._db() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute('SELECT 1 FROM execution_leases WHERE realm=? AND tenant=? AND skill_id=? AND (expires_at IS NULL OR expires_at>?)',(realm,tenant,skill_id,time.time())).fetchone():raise ValueError('active execution lease')
            records=self.records(db)
            if (skill_id,version) not in records:raise ValueError('version not installed')
            # Pin dependencies to currently active versions; never silently upgrade.
            active=dict(db.execute('SELECT skill_id,version FROM activations WHERE realm=? AND tenant=?',(realm,tenant)))
            active[skill_id]=version
            lock=resolve(records,[skill_id],active)
            for item in lock['skills']:
                if item['skill_id']!=skill_id and active.get(item['skill_id'])!=item['version']:
                    raise ValueError('dependency not activated for tenant')
            db.execute('INSERT INTO activations VALUES(?,?,?,?) ON CONFLICT(realm,tenant,skill_id) DO UPDATE SET version=excluded.version',(realm,tenant,skill_id,version))
            return lock
    def deactivate(self,realm,tenant,skill_id):
        with self._db() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute('SELECT 1 FROM execution_leases WHERE realm=? AND tenant=? AND skill_id=? AND (expires_at IS NULL OR expires_at>?)',(realm,tenant,skill_id,time.time())).fetchone():raise ValueError('active execution lease')
            active=dict(db.execute('SELECT skill_id,version FROM activations WHERE realm=? AND tenant=?',(realm,tenant)))
            if skill_id not in active:return False
            records=self.records(db)
            for other,ver in active.items():
                if other!=skill_id and skill_id in [x['skill_id'] for x in resolve(records,[other],active)['skills']]:
                    raise ValueError('active dependent requires this skill')
            db.execute('DELETE FROM activations WHERE realm=? AND tenant=? AND skill_id=?',(realm,tenant,skill_id))
            return True
    def active_manifest(self,realm,tenant,skill_id):
        with self._db() as db:
            row=db.execute('SELECT p.manifest FROM packages p JOIN activations a ON a.skill_id=p.skill_id AND a.version=p.version WHERE a.realm=? AND a.tenant=? AND a.skill_id=?',(realm,tenant,skill_id)).fetchone()
            return json.loads(row[0]) if row else None

    def recover_expired_leases(self, *, now=None):
        """Remove only expired tokenized leases; legacy NULL leases require manual review."""
        timestamp=time.time() if now is None else now
        with self._db() as db:
            db.execute('BEGIN IMMEDIATE')
            return db.execute('DELETE FROM execution_leases WHERE expires_at IS NOT NULL AND expires_at<=?',(timestamp,)).rowcount

    def renew_lease(self, operation_id, token, *, ttl=60, now=None):
        if ttl<=0: raise ValueError('invalid ttl')
        timestamp=time.time() if now is None else now
        with self._db() as db:
            db.execute('BEGIN IMMEDIATE')
            return db.execute('UPDATE execution_leases SET expires_at=? WHERE operation_id=? AND token=? AND expires_at>?',(timestamp+ttl,operation_id,token,timestamp)).rowcount==1

    @contextmanager
    def execution_lease(self,realm,tenant,skill_id,version,operation_id,*,ttl=60,now=None):
        if ttl<=0: raise ValueError('invalid ttl')
        timestamp=time.time() if now is None else now
        token=uuid.uuid4().hex
        with self._db() as db:
            db.execute('BEGIN IMMEDIATE')
            # Recover abandoned tokenized leases without deleting legacy records.
            db.execute('DELETE FROM execution_leases WHERE expires_at IS NOT NULL AND expires_at<=?',(timestamp,))
            row=db.execute('SELECT version FROM activations WHERE realm=? AND tenant=? AND skill_id=?',(realm,tenant,skill_id)).fetchone()
            if row!=(version,):raise ValueError('activation changed')
            db.execute('INSERT INTO execution_leases(realm,tenant,skill_id,operation_id,token,expires_at) VALUES(?,?,?,?,?,?)',(realm,tenant,skill_id,operation_id,token,timestamp+ttl))
        try:
            yield token
        finally:
            with self._db() as db:
                db.execute('BEGIN IMMEDIATE')
                db.execute('DELETE FROM execution_leases WHERE operation_id=? AND token=?',(operation_id,token))
