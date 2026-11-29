"""Fail-closed catalog gate for trusted local skills; not a hostile-code sandbox."""
import json, hashlib, importlib.util, pathlib
from budget_pipeline import BudgetPipeline
from admission_gateway import AdmissionRejected
from catalog import Catalog
from admission_gateway import AdmissionGateway
from integrated_executor import IntegratedExecutor

class CatalogGateError(Exception): pass

class CatalogPipeline(BudgetPipeline):
    def __init__(self, store, catalog: Catalog, trusted_modules: dict, *, trusted_identity, limits=None):
        if not isinstance(catalog, Catalog): raise TypeError('Catalog required')
        self.skill_catalog = catalog
        self.trusted_modules = dict(trusted_modules)
        self.module_digests = {}
        for key, module in self.trusted_modules.items():
            spec = importlib.util.find_spec(module)
            if not spec or not spec.origin or not pathlib.Path(spec.origin).is_file():
                raise ValueError('trusted module missing: '+str(module))
            self.module_digests[key] = hashlib.sha256(pathlib.Path(spec.origin).read_bytes()).hexdigest()
        # Build an executor catalog only from the currently installed immutable records.
        with catalog._db() as db:
            records=catalog.records(db)
        runnable={}
        for (sid,version),manifest in records.items():
            module=self.trusted_modules.get((sid,version))
            if module is not None:
                # No two versions of one skill may be bound to different code via this mapping.
                # Admission checks the active version and execution rechecks it.
                runnable[sid]=(manifest,module)
        super().__init__(store,runnable,trusted_identity=trusted_identity,limits=limits)

    def _module_verified(self,sid,version):
        module=self.trusted_modules.get((sid,version))
        if not module:return False
        spec=importlib.util.find_spec(module)
        return bool(spec and spec.origin and pathlib.Path(spec.origin).is_file() and
                    hashlib.sha256(pathlib.Path(spec.origin).read_bytes()).hexdigest()==self.module_digests.get((sid,version)))

    def _verified(self,realm,tenant,sid,version):
        with self.skill_catalog._db() as db:
            row=db.execute('''SELECT p.manifest FROM activations a JOIN packages p
              ON p.skill_id=a.skill_id AND p.version=a.version
              WHERE a.realm=? AND a.tenant=? AND a.skill_id=? AND a.version=?''',
              (realm,tenant,sid,version)).fetchone()
            if not row:return None
            manifest=json.loads(row[0])
            active=dict(db.execute('SELECT skill_id,version FROM activations WHERE realm=? AND tenant=?',(realm,tenant)))
            for dep in manifest['dependencies']:
                if dep not in active:return None
            return manifest, {dep:active[dep] for dep in manifest['dependencies']}

    def submit(self,session,skill_id,request,*,idempotency_key,approval=None,now=None):
        # Host-trusted identity must be consistent with request before querying activations.
        from policy import Principal,Request
        principal=self.admission.trusted_identity(session)
        if not isinstance(principal,Principal) or not principal.verified or not isinstance(request,Request):
            raise AdmissionRejected(('UNAUTHORIZED',))
        if (principal.realm,principal.tenant_id)!=(request.realm,request.tenant_id):
            raise AdmissionRejected(('UNAUTHORIZED',))
        active=self.skill_catalog.active_manifest(request.realm,request.tenant_id,skill_id)
        if not active:raise AdmissionRejected(('SKILL_NOT_ACTIVE',))
        version=active['version']
        if not self._module_verified(skill_id,version):
            raise AdmissionRejected(('EXECUTOR_UNAVAILABLE',))
        verified=self._verified(request.realm,request.tenant_id,skill_id,version)
        if verified is None:raise AdmissionRejected(('DEPENDENCY_UNRESOLVED',))
        manifest,locks=verified
        # Temporarily bind exact active manifest; this object is local to this pipeline instance.
        # The catalog is rechecked at execution to prevent stale activation from running.
        local_admission=AdmissionGateway(self.store,{skill_id:(manifest,self.trusted_modules[(skill_id,version)])},trusted_identity=self.admission.trusted_identity)
        return local_admission.submit(session,skill_id,request,idempotency_key=idempotency_key,
                                      approval=approval,locked_versions=locks,now=now)

    def work_once(self,worker,*,now=None,ttl=30):
        # Claim through durable store; validate activation, pinned version and dependencies
        # before allowing any subprocess to start.
        claimed=self.store.claim(worker,ttl=ttl,now=now)
        self.store.reconcile_terminal()
        if claimed is None:return None
        op,epoch=claimed
        row=self.store.db.execute('SELECT plan_json,payload_json FROM operations WHERE id=?',(op,)).fetchone()
        if not row or not row[0] or not row[1]:
            self.store.fail(op,worker,epoch,'missing operation data',now=now)
            return op
        plan=json.loads(row[0]); payload=json.loads(row[1])
        sid,version=plan['skill_id'],plan['version']
        verified=self._verified(plan['realm'],plan['tenant_id'],sid,version)
        if not verified or verified[1]!=plan['dependencies'] or not self._module_verified(sid,version):
            self.store.fail(op,worker,epoch,'catalog activation/version/dependency mismatch',now=now)
            return op
        manifest,_=verified
        local_executor=IntegratedExecutor(self.store,{sid:(manifest,self.trusted_modules[(sid,version)])},limits=self.executor.limits)
        reservation=self.store.db.execute('SELECT reserved_micro,state FROM budget_reservations WHERE operation_id=?',(op,)).fetchone()
        if not reservation or reservation[1]!='RESERVED' or reservation[0]!=0:
            self.store.fail(op,worker,epoch,'budget reservation unavailable or unmetered',now=now)
            return op
        try:
            with self.skill_catalog.execution_lease(plan['realm'],plan['tenant_id'],sid,version,op,ttl=max(ttl, self.executor.limits.wall_seconds+5)):
                if not self._module_verified(sid,version):raise ValueError('module digest mismatch')
                local_executor.execute_claimed(op,worker,epoch,payload,now=now)
        except Exception as exc:
            state=self.store.get(op)
            if state and state['status']=='RUNNING':
                from durable_store import NotClaimed
                try:self.store.fail(op,worker,epoch,type(exc).__name__,now=now)
                except NotClaimed:pass
        return op
