"""Step 14: trusted-module subprocess adapter for already-admitted durable operations.
The admission plan must be produced by the step 10 admission layer; do not accept plans
from untrusted callers. This adapter does not itself authenticate the caller.
"""
import json, time
from jsonschema import Draft202012Validator
from durable_store import canonical_hash, NotClaimed
from isolated_runner import execute, Limits, IsolationError

class Rejected(Exception): pass

class IntegratedExecutor:
    def __init__(self, store, catalog, *, limits=Limits()):
        # catalog: skill_id -> (validated manifest, trusted bundled module name)
        self.store, self.catalog, self.limits = store, dict(catalog), limits

    def execute_claimed(self, op_id, worker, epoch, payload, *, now=None):
        timestamp = int(time.time()) if now is None else now
        row = self.store.db.execute('SELECT plan_json,request_hash,status,worker,epoch,lease_until FROM operations WHERE id=?', (op_id,)).fetchone()
        if not row: raise Rejected('unknown operation')
        plan_json, stored_hash, status, owner, current_epoch, lease = row
        if status != 'RUNNING' or owner != worker or current_epoch != epoch or lease is None or lease <= timestamp:
            raise NotClaimed('stale or expired lease')
        plan = json.loads(plan_json)
        if canonical_hash({'plan': {k:v for k,v in plan.items() if k != 'operation_id'}, 'payload': payload}) != stored_hash:
            raise Rejected('request mismatch')
        skill_id = plan['skill_id']
        if skill_id not in self.catalog: raise Rejected('unregistered skill')
        manifest, module = self.catalog[skill_id]
        if manifest['skill_id'] != skill_id or manifest['version'] != plan['version']:
            raise Rejected('skill/version mismatch')
        if manifest['execution']['side_effects'] or manifest['execution']['mode'] not in ('local','reasoning'):
            raise Rejected('side effects prohibited')
        if not Draft202012Validator(manifest['input_schema']).is_valid(payload):
            raise Rejected('invalid input')
        try:
            result = execute(module, payload, allowed_modules={module}, limits=self.limits)
            if not Draft202012Validator(manifest['output_schema']).is_valid(result):
                raise Rejected('invalid output')
        except Exception as exc:
            # A timeout or crash is retried only according to the durable store attempt budget.
            # A stale lease cannot be overwritten by an obsolete worker.
            self.store.fail(op_id, worker, epoch, type(exc).__name__, backoff=0, now=timestamp)
            raise
        # finalize checks the fencing token and unexpired lease atomically.
        self.store.finalize(op_id, worker, epoch, result, now=int(time.time()) if now is None else now)
        return result
