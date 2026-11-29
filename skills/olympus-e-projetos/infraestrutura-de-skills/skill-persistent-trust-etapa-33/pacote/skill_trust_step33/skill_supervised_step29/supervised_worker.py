"""Step 29: supervised trusted local execution, cancellable process and heartbeat."""
import hashlib, importlib.util, json, os, pathlib, signal, subprocess, sys, tempfile, time
from jsonschema import Draft202012Validator
from durable_store import NotClaimed, canonical_hash
from unified_worker import UnifiedWorker, UnifiedClaimRejected
from lease_control import LeaseStore, Heartbeat
from isolated_runner import Limits, _limit_process, ExecutionTimeout, ExecutionFailure, OutputLimit

class Interrupted(Exception): pass

class SupervisedWorker(UnifiedWorker):
    def __init__(self,store,trusted_catalog,*,limits=None,heartbeat_interval=0.2,lease_ttl=3):
        if not isinstance(store,LeaseStore):raise TypeError('LeaseStore required')
        super().__init__(store,trusted_catalog,limits=limits)
        if lease_ttl < 2 or not 0 < heartbeat_interval < lease_ttl/2:raise ValueError('heartbeat configuration')
        self.heartbeat_interval,self.lease_ttl=heartbeat_interval,lease_ttl
        self.db_path=store.db.execute("PRAGMA database_list").fetchone()[2]

    def _run(self,module,payload,op,worker,epoch,heartbeat):
        limits=self.limits
        body=json.dumps(payload,allow_nan=False).encode()
        if len(body)>limits.input_bytes:raise ValueError('input too large')
        script=pathlib.Path(__file__).with_name('worker.py')
        with tempfile.TemporaryDirectory(prefix='skill-run-') as temp:
            env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8','PYTHONPATH':str(script.parent),'PYTHONDONTWRITEBYTECODE':'1'}
            p=subprocess.Popen([sys.executable,'-I',str(script),module],cwd=temp,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env,preexec_fn=lambda:_limit_process(limits))
            start=time.monotonic()
            try:
                p.stdin.write(body);p.stdin.close();p.stdin=None
                while p.poll() is None:
                    if heartbeat.lost:raise Interrupted('lease lost')
                    # Read cancellation using a separate connection; never share SQLite connections across threads.
                    probe=LeaseStore(self.db_path)
                    try:
                        row=probe.db.execute('SELECT status,cancel_requested,worker,epoch,lease_until FROM operations WHERE id=?',(op,)).fetchone()
                    finally:probe.close()
                    if not row or row[0]!='RUNNING' or row[1] or row[2]!=worker or row[3]!=epoch or row[4]<=int(time.time()):
                        raise Interrupted('cancelled or stale')
                    if time.monotonic()-start>=limits.wall_seconds:raise ExecutionTimeout('wall timeout')
                    time.sleep(min(0.05,self.heartbeat_interval/2))
                out,err=p.communicate() if p.stdin is None else (p.stdout.read(),p.stderr.read())
                if len(out)>limits.output_bytes or len(err)>limits.output_bytes:raise OutputLimit('output too large')
                if p.returncode:raise ExecutionFailure('child failed')
                result=json.loads(out)
                if not isinstance(result,dict):raise ExecutionFailure('invalid result')
                return result
            finally:
                if p.poll() is None:
                    os.killpg(p.pid,signal.SIGKILL)
                p.wait()
                p.stdout.close();p.stderr.close()

    def work_once(self,worker,ttl=None,now=None):
        if now is not None:raise ValueError('supervised worker requires real clock')
        ttl=self.lease_ttl if ttl is None else ttl
        if ttl != self.lease_ttl:raise ValueError('lease ttl must match heartbeat')
        claimed=self.claim(worker,ttl)
        if not claimed:return None
        op,epoch=claimed
        heartbeat=Heartbeat(self.db_path,op,worker,epoch,ttl=ttl,interval=self.heartbeat_interval).start()
        try:
            row=self.store.db.execute('SELECT plan_json,payload_json,request_hash FROM operations WHERE id=?',(op,)).fetchone()
            plan,payload,request_hash=json.loads(row[0]),json.loads(row[1]),row[2]
            key=(plan['skill_id'],plan['version'])
            if key not in self.catalog:raise UnifiedClaimRejected('not trusted')
            manifest,module=self.catalog[key]
            if canonical_hash(manifest)!=plan['manifest_sha256']:raise UnifiedClaimRejected('manifest changed')
            if canonical_hash({'plan':{k:v for k,v in plan.items() if k!='operation_id'},'payload':payload})!=request_hash:raise UnifiedClaimRejected('request mismatch')
            spec=importlib.util.find_spec(module)
            if not spec or hashlib.sha256(pathlib.Path(spec.origin).read_bytes()).hexdigest()!=self.digests[key]:raise UnifiedClaimRejected('module changed')
            if manifest['execution']['side_effects']:raise UnifiedClaimRejected('side effects prohibited')
            if not Draft202012Validator(manifest['input_schema']).is_valid(payload):raise UnifiedClaimRejected('invalid input')
            result=self._run(module,payload,op,worker,epoch,heartbeat)
            if not Draft202012Validator(manifest['output_schema']).is_valid(result):raise UnifiedClaimRejected('invalid output')
            if heartbeat.lost:raise Interrupted('heartbeat lost')
            self.store.finalize(op,worker,epoch,result)
            return op,result
        except Exception as exc:
            try:
                row=self.store.db.execute('SELECT cancel_requested FROM operations WHERE id=?',(op,)).fetchone()
                if row and row[0]:self.store.settle_cancelled(op,worker,epoch)
                else:self.store.fail(op,worker,epoch,type(exc).__name__,backoff=0)
            except NotClaimed:pass
            return op,None
        finally:heartbeat.stop()
