"""End-to-end local pipeline for trusted side-effect-free skills. No HTTP auth or sandbox."""
import json
from admission_gateway import AdmissionGateway
from integrated_executor import IntegratedExecutor
from durable_store import NotClaimed

class Pipeline:
    def __init__(self, store, catalog, *, trusted_identity, limits=None):
        self.store = store
        self.admission = AdmissionGateway(store, catalog, trusted_identity=trusted_identity)
        self.executor = IntegratedExecutor(store, catalog, **({'limits': limits} if limits is not None else {}))

    def submit(self, session, skill_id, request, *, idempotency_key, approval=None, now=None):
        return self.admission.submit(session, skill_id, request, idempotency_key=idempotency_key, approval=approval, now=now)

    def work_once(self, worker, *, now=None, ttl=30):
        claimed = self.store.claim(worker, ttl=ttl, now=now)
        if claimed is None:
            return None
        op, epoch = claimed
        row = self.store.db.execute('SELECT payload_json FROM operations WHERE id=?', (op,)).fetchone()
        if row is None or row[0] is None:
            self.store.fail(op, worker, epoch, 'missing persisted payload', now=now)
            return op
        payload = json.loads(row[0])
        try:
            self.executor.execute_claimed(op, worker, epoch, payload, now=now)
        except Exception as exc:
            # Executor handles subprocess errors; fail closed for validation/catalog errors.
            state = self.store.get(op)
            if state and state['status'] == 'RUNNING':
                try:
                    self.store.fail(op, worker, epoch, type(exc).__name__, now=now)
                except NotClaimed:
                    pass
        return op

    def result(self, op, *, principal):
        """Principal MUST come from trusted server auth; never from request body."""
        if not principal.verified:
            return None
        row = self.store.db.execute('SELECT tenant,realm,status,result_json,error FROM operations WHERE id=?', (op,)).fetchone()
        if not row or row[0] != principal.tenant_id or row[1] != principal.realm:
            return None
        return {'status':row[2], 'result':json.loads(row[3]) if row[3] is not None else None, 'error':row[4]}
