"""Read-only deterministic negative gate: no automatic production release."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent.parent
r=json.loads((ROOT/'CONTROLE_DE_LIBERACAO.json').read_text())
assert r['stage_40_started'] is False
assert r['deployed'] is False
assert r['release_gate'] == 'BLOCKED_EXTERNAL_VALIDATION'
new=json.loads((ROOT/'RELEASE_GATE.json').read_text())
assert new['release_status']=='BLOCKED' and new['stage_40_started'] is False
assert new['deploy_executed'] is False and new['release_approval'] is False
print('PASS: production release gate remains BLOCKED_EXTERNAL_VALIDATION')
