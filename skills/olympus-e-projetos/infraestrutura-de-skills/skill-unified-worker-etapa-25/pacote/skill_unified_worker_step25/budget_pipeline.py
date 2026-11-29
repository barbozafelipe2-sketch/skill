"""Budget-gated pipeline for trusted, side-effect-free local skills.
Nonzero-cost execution requires a trusted metering integration (not provided here).
"""
import json
from decimal import Decimal
from pipeline import Pipeline
from budget import BudgetStore, InvalidAmount
from durable_store import NotClaimed

class MeterUnavailable(Exception): pass

class BudgetPipeline(Pipeline):
    def __init__(self, store, catalog, *, trusted_identity, limits=None, cost_meter=None):
        if not isinstance(store, BudgetStore):
            raise TypeError('BudgetStore required: never silently bypass reservation')
        super().__init__(store, catalog, trusted_identity=trusted_identity, limits=limits)
        self.cost_meter = cost_meter

    def work_once(self, worker, *, now=None, ttl=30):
        # Recover terminal expired leases and release their reservations even when queue is empty.
        claimed = self.store.claim(worker, ttl=ttl, now=now)
        self.store.reconcile_terminal()
        if claimed is None:
            return None
        op, epoch = claimed
        row = self.store.db.execute('SELECT payload_json,plan_json FROM operations WHERE id=?', (op,)).fetchone()
        if not row or row[0] is None:
            self.store.fail(op, worker, epoch, 'missing persisted payload', now=now)
            return op
        payload, plan = json.loads(row[0]), json.loads(row[1])
        reservation = self.store.db.execute('SELECT reserved_micro,state FROM budget_reservations WHERE operation_id=?', (op,)).fetchone()
        if not reservation or reservation[1] != 'RESERVED':
            self.store.fail(op, worker, epoch, 'missing valid budget reservation', now=now)
            return op
        # Cost accounting is not inferred from a caller-supplied result or guessed as zero.
        # Only explicitly zero-cost local skills are currently runnable.
        if reservation[0] != 0:
            self.store.fail(op, worker, epoch, 'cost metering unavailable for paid execution', now=now)
            return op
        try:
            self.executor.execute_claimed(op, worker, epoch, payload, now=now)
        except Exception as exc:
            state = self.store.get(op)
            if state and state['status'] == 'RUNNING':
                try: self.store.fail(op, worker, epoch, type(exc).__name__, now=now)
                except NotClaimed: pass
        return op

    def reconcile(self, *, now=None):
        # Expire exhausted leases through the store's transactional claim path.
        # No claim is made here: the host should call work_once periodically.
        return self.store.reconcile_terminal()
