import copy, json, unittest
from pathlib import Path
from policy import Principal, Request, Approval, authorize, canonical_hash

BASE = json.loads((Path(__file__).parent/'skill_contract_v01'/'manifest.example.json').read_text())
M = copy.deepcopy(BASE)
M['kind']='tool'
M['permissions']={'scopes':['reports.write'], 'approval_required':True, 'data_classification':'confidential'}
M['execution']={'mode':'sync', 'idempotency':'required','side_effects':True}
M['limits']={'timeout_ms':1000,'max_retries':2,'max_cost_usd':1.0}
P=Principal('user-1',True,'commercial','tenant-1',frozenset({'reports.write'}))
R=Request('commercial','tenant-1',{'x':1},'op-1',0.5,500,1)
A=Approval('user-1','commercial','tenant-1',M['skill_id'],M['version'],'op-1',canonical_hash(R.input_payload),True)

class PolicyTests(unittest.TestCase):
    def check_denied(self, reason, m=M, p=P, r=R, a=A):
        result=authorize(m,p,r,a)
        self.assertFalse(result.allowed)
        self.assertIn(reason,result.reasons)
    def test_allow_exact(self): self.assertTrue(authorize(M,P,R,A).allowed)
    def test_unverified(self): self.check_denied('unverified_identity',p=Principal(P.subject,False,P.realm,P.tenant_id,P.scopes))
    def test_missing_scope(self): self.check_denied('missing_scope',p=Principal(P.subject,True,P.realm,P.tenant_id,frozenset()))
    def test_cross_realm(self): self.check_denied('realm_or_tenant_mismatch',r=Request('personal',R.tenant_id,R.input_payload,R.operation_id,R.estimated_cost_usd,R.requested_timeout_ms,R.requested_retries))
    def test_cross_tenant(self): self.check_denied('realm_or_tenant_mismatch',r=Request(R.realm,'tenant-2',R.input_payload,R.operation_id,R.estimated_cost_usd,R.requested_timeout_ms,R.requested_retries))
    def test_no_approval(self): self.check_denied('approval_required',a=None)
    def test_denied_approval(self): self.check_denied('approval_required',a=Approval(A.subject,A.realm,A.tenant_id,A.skill_id,A.skill_version,A.operation_id,A.payload_sha256,False))
    def test_approval_wrong_payload(self): self.check_denied('approval_context_mismatch',r=Request(R.realm,R.tenant_id,{'x':2},R.operation_id,R.estimated_cost_usd,R.requested_timeout_ms,R.requested_retries))
    def test_approval_wrong_operation(self): self.check_denied('approval_context_mismatch',r=Request(R.realm,R.tenant_id,R.input_payload,'op-2',R.estimated_cost_usd,R.requested_timeout_ms,R.requested_retries))
    def test_approval_wrong_subject(self): self.check_denied('approval_context_mismatch',a=Approval('other',A.realm,A.tenant_id,A.skill_id,A.skill_version,A.operation_id,A.payload_sha256,True))
    def test_cost_over(self): self.check_denied('cost_limit',r=Request(R.realm,R.tenant_id,R.input_payload,R.operation_id,1.1,R.requested_timeout_ms,R.requested_retries))
    def test_timeout_over(self): self.check_denied('timeout_limit',r=Request(R.realm,R.tenant_id,R.input_payload,R.operation_id,R.estimated_cost_usd,1001,R.requested_retries))
    def test_retries_over(self): self.check_denied('retry_limit',r=Request(R.realm,R.tenant_id,R.input_payload,R.operation_id,R.estimated_cost_usd,R.requested_timeout_ms,3))
    def test_invalid_manifest(self):
        m=copy.deepcopy(M);m['execution']['idempotency']='best_effort';self.check_denied('invalid_manifest',m=m)
    def test_readonly_no_approval(self):
        self.assertTrue(authorize(BASE,Principal('user',True,'personal','t',frozenset()),Request('personal','t',{},'op',0,100,0)).allowed)
    def test_unknown_realm(self): self.check_denied('invalid_realm',r=Request('other','tenant-1',R.input_payload,R.operation_id,R.estimated_cost_usd,R.requested_timeout_ms,R.requested_retries))
    def test_missing_operation(self): self.check_denied('missing_operation_id',r=Request(R.realm,R.tenant_id,R.input_payload,'',R.estimated_cost_usd,R.requested_timeout_ms,R.requested_retries))
    def test_missing_tenant(self): self.check_denied('missing_tenant',r=Request(R.realm,'',R.input_payload,R.operation_id,R.estimated_cost_usd,R.requested_timeout_ms,R.requested_retries))
    def test_negative_cost(self): self.check_denied('cost_limit',r=Request(R.realm,R.tenant_id,R.input_payload,R.operation_id,-1,R.requested_timeout_ms,R.requested_retries))
    def test_nonfinite_payload(self): self.check_denied('invalid_payload',r=Request(R.realm,R.tenant_id,{'x':float('nan')},R.operation_id,R.estimated_cost_usd,R.requested_timeout_ms,R.requested_retries))

if __name__=='__main__': unittest.main()
