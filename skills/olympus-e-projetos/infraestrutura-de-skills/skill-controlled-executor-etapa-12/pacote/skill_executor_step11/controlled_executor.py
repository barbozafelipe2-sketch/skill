"""Step 12: in-process allowlisted pure-function executor, not a sandbox."""
import json
from jsonschema import Draft202012Validator
from durable_store import canonical_hash, NotClaimed

class ExecutionRejected(Exception): pass

class ControlledExecutor:
    def __init__(self, store, catalog):
        # catalog: skill_id -> (validated manifest, trusted local callable)
        self.store=store
        self.catalog=dict(catalog)

    def execute_claimed(self, op_id, worker, epoch, payload, *, now=None):
        row=self.store.db.execute('SELECT plan_json,request_hash,status,worker,epoch,lease_until FROM operations WHERE id=?',(op_id,)).fetchone()
        if not row: raise ExecutionRejected('unknown operation')
        plan_json,stored_hash,status,owner,current_epoch,lease=row
        import time
        timestamp=int(time.time()) if now is None else now
        if status!='RUNNING' or owner!=worker or current_epoch!=epoch or lease is None or lease<=timestamp:
            raise NotClaimed('stale or expired lease')
        plan=json.loads(plan_json)
        actual_hash=canonical_hash({'plan':{k:v for k,v in plan.items() if k!='operation_id'},'payload':payload})
        if actual_hash!=stored_hash: raise ExecutionRejected('request payload mismatch')
        skill_id=plan['skill_id']
        if skill_id not in self.catalog: raise ExecutionRejected('unregistered skill')
        manifest, fn=self.catalog[skill_id]
        if manifest['version']!=plan['version']: raise ExecutionRejected('version mismatch')
        if manifest['execution']['side_effects'] or manifest['execution']['mode'] not in ('reasoning','local'):
            raise ExecutionRejected('only pure local adapters allowed')
        if not Draft202012Validator(manifest['input_schema']).is_valid(payload):
            raise ExecutionRejected('invalid input')
        try:
            result=fn(json.loads(json.dumps(payload)))
            if not Draft202012Validator(manifest['output_schema']).is_valid(result):
                raise ExecutionRejected('invalid output')
        except Exception as exc:
            # Reject and mark failure; avoid leaking sensitive exception details.
            self.store.fail(op_id,worker,epoch,type(exc).__name__,backoff=0,now=timestamp)
            raise
        self.store.finalize(op_id,worker,epoch,result,now=timestamp)
        return result

def unit_economics(payload):
    return {'contribution':payload['revenue']-payload['variable_cost']}
