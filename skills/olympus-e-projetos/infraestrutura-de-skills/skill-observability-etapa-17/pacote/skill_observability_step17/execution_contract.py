"""Execution admission contract v0.1. No actual execution, I/O or durable reservations."""
from dataclasses import dataclass, asdict
from enum import Enum
from typing import Any
import json
from jsonschema import Draft202012Validator
from policy import Principal, Request, Approval, authorize

class ErrorCode(str, Enum):
    INVALID_MANIFEST='INVALID_MANIFEST'
    INVALID_INPUT='INVALID_INPUT'
    UNAUTHORIZED='UNAUTHORIZED'
    DEPENDENCY_UNRESOLVED='DEPENDENCY_UNRESOLVED'
    VERSION_CONFLICT='VERSION_CONFLICT'
    BUDGET_EXCEEDED='BUDGET_EXCEEDED'
    TIMEOUT_LIMIT='TIMEOUT_LIMIT'
    RETRY_LIMIT='RETRY_LIMIT'
    IDEMPOTENCY_REQUIRED='IDEMPOTENCY_REQUIRED'
    EXECUTOR_UNAVAILABLE='EXECUTOR_UNAVAILABLE'

@dataclass(frozen=True)
class Admission:
    accepted: bool
    operation_id: str
    skill_id: str
    version: str
    state: str
    errors: tuple[str,...]
    execution_plan: dict | None

REASON_MAP={'cost_limit':ErrorCode.BUDGET_EXCEEDED,'timeout_limit':ErrorCode.TIMEOUT_LIMIT,'retry_limit':ErrorCode.RETRY_LIMIT}

def admit(manifest:dict, principal:Principal, request:Request, approval:Approval|None=None, *, locked_versions:dict[str,str]|None=None, idempotency_key:str|None=None)->Admission:
    """Validate and authorize an immutable plan; does not reserve budget or execute.

    locked_versions is trusted by the caller. Every required dependency must be pinned.
    Host must enforce idempotency, budget, identity, and approvals transactionally.
    """
    skill_id=str(manifest.get('skill_id','')) if isinstance(manifest,dict) else ''
    version=str(manifest.get('version','')) if isinstance(manifest,dict) else ''
    operation_id=request.operation_id if isinstance(request.operation_id,str) else ''
    from validate_manifest import validate
    if validate(manifest):
        return Admission(False,operation_id,skill_id,version,'REJECTED',(ErrorCode.INVALID_MANIFEST.value,),None)
    problems=[]
    schema=manifest['input_schema']
    try:
        validator=Draft202012Validator(schema)
        validator.check_schema(schema)
        if not validator.is_valid(request.input_payload):problems.append(ErrorCode.INVALID_INPUT.value)
    except Exception:
        problems.append(ErrorCode.INVALID_MANIFEST.value)
    if manifest['execution']['idempotency']=='required' and (not isinstance(idempotency_key,str) or not idempotency_key.strip()):
        problems.append(ErrorCode.IDEMPOTENCY_REQUIRED.value)
    locks=locked_versions if isinstance(locked_versions,dict) else {}
    if any(dep not in locks or not isinstance(locks[dep],str) or not locks[dep] for dep in manifest['dependencies']):
        problems.append(ErrorCode.DEPENDENCY_UNRESOLVED.value)
    decision=authorize(manifest,principal,request,approval)
    if not decision.allowed:
        problems.extend(REASON_MAP.get(reason,ErrorCode.UNAUTHORIZED).value for reason in decision.reasons)
    if problems:
        return Admission(False,operation_id,skill_id,version,'REJECTED',tuple(sorted(set(problems))),None)
    plan={'operation_id':operation_id,'skill_id':skill_id,'version':version,'realm':request.realm,'tenant_id':request.tenant_id,'dependencies':{dep:locks[dep] for dep in manifest['dependencies']},'mode':manifest['execution']['mode'],'idempotency_key':idempotency_key,'timeout_ms':request.requested_timeout_ms,'max_retries':request.requested_retries,'estimated_cost_usd':request.estimated_cost_usd}
    return Admission(True,operation_id,skill_id,version,'ADMITTED',(),plan)

STATES={'ADMITTED':{'QUEUED','RUNNING','CANCELLED'},'QUEUED':{'RUNNING','CANCELLED'},'RUNNING':{'SUCCEEDED','FAILED','TIMED_OUT','CANCELLED'},'SUCCEEDED':set(),'FAILED':set(),'TIMED_OUT':set(),'CANCELLED':set()}

def valid_transition(current:str, target:str)->bool:
    return target in STATES.get(current,set())

def error_envelope(code:ErrorCode, operation_id:str, message:str, retryable:bool=False)->dict:
    return {'ok':False,'operation_id':operation_id,'error':{'code':code.value,'message':message,'retryable':bool(retryable)}}
