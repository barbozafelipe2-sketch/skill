"""Local cooperative supervisor for trusted SQLite skill workers.

One database connection per supervisor; run one tick at a time. No deployment,
network daemon, process killing, or guarantee of external exactly-once effects.
"""
import time
import threading
from dataclasses import dataclass
from recovery import RecoveryManager

@dataclass(frozen=True)
class SupervisorConfig:
    poll_seconds: float = 0.25
    recovery_seconds: float = 5.0
    lease_seconds: int = 30
    batch_size: int = 100
    def __post_init__(self):
        if not (0.01 <= self.poll_seconds <= 3600 and 0.01 <= self.recovery_seconds <= 86400):
            raise ValueError('invalid interval')
        if not isinstance(self.lease_seconds, int) or isinstance(self.lease_seconds,bool) or self.lease_seconds < 1:
            raise ValueError('invalid lease')
        if not isinstance(self.batch_size,int) or isinstance(self.batch_size,bool) or not 1 <= self.batch_size <= 10000:
            raise ValueError('invalid batch')

class Supervisor:
    def __init__(self, worker, store, *, name='local-worker', config=None, clock=None):
        if not name or not isinstance(name,str): raise ValueError('invalid worker name')
        self.worker, self.store, self.name = worker, store, name
        self.config = config or SupervisorConfig()
        self.clock = clock or time.monotonic
        self.stop_event = threading.Event()
        self.next_recovery = None
        self.stats = {'ticks':0,'worked':0,'idle':0,'recoveries':0,'requeued':0,'failed':0,'released':0,'errors':0}
        self.last_error = None

    def tick(self):
        """One synchronous unit. Caller must serialize ticks on this instance."""
        if self.stop_event.is_set(): return False
        now=self.clock()
        if self.next_recovery is None or now >= self.next_recovery:
            try:
                result=RecoveryManager(self.store).sweep(batch_size=self.config.batch_size)
                self.stats['recoveries']+=1
                self.stats['requeued']+=result['expired_requeued']
                self.stats['failed']+=result['expired_failed']
                self.stats['released']+=result['terminal_reservations_released']
                self.next_recovery=now+self.config.recovery_seconds
            except Exception as exc:
                self.stats['errors']+=1
                self.last_error=f'{type(exc).__name__}: {exc}'
                # Retry at next poll; do not process new work after recovery failure.
                return False
        if self.stop_event.is_set(): return False
        try:
            result=self.worker.work_once(self.name,ttl=self.config.lease_seconds)
            self.stats['ticks']+=1
            self.stats['worked' if result is not None else 'idle']+=1
            return result is not None
        except Exception as exc:
            self.stats['errors']+=1
            self.last_error=f'{type(exc).__name__}: {exc}'
            return False

    def run(self, *, max_ticks=None):
        """Blocking loop. Stop from another thread with stop(). No background task created."""
        if max_ticks is not None and (not isinstance(max_ticks,int) or isinstance(max_ticks,bool) or max_ticks<0):
            raise ValueError('invalid max_ticks')
        n=0
        while not self.stop_event.is_set() and (max_ticks is None or n<max_ticks):
            self.tick()
            n+=1
            if not self.stop_event.is_set() and (max_ticks is None or n<max_ticks):
                self.stop_event.wait(self.config.poll_seconds)
        return dict(self.stats)

    def stop(self):
        """Cooperative stop: in-flight synchronous execution must finish first."""
        self.stop_event.set()
