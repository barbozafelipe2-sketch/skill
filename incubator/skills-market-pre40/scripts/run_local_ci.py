"""Sequential local smoke runner with separate source and reference regressions."""
from pathlib import Path
import json
import subprocess
import sys
import time
ROOT=Path(__file__).resolve().parent.parent
STEPS=[
    ('integrity',[sys.executable,str(ROOT/'scripts/check_original_files.py')],ROOT),
    ('stage33_integrated',[sys.executable,'-m','unittest','discover','-p','test_*.py','-q'],ROOT/'skill_trust_step33'),
    ('reference',[sys.executable,'-W','error','-m','unittest','discover','-s','tests','-q'],ROOT/'candidate_34_39_reference'),
    ('compile',[sys.executable,'-m','compileall','-q','skill_trust_step33','candidate_34_39_reference','scripts'],ROOT),
    ('release_blocked',[sys.executable,str(ROOT/'scripts/check_release_block.py')],ROOT),
]
results={}
for name,cmd,cwd in STEPS:
    start=time.monotonic()
    try:
        output=subprocess.run(cmd,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=420)
        rc=output.returncode;detail=output.stdout[-3000:]
    except subprocess.TimeoutExpired as exc:
        rc=124;detail='timeout; full run not approved'
    results[name]={'exit_code':rc,'seconds':round(time.monotonic()-start,3),'output_tail':detail}
    print(f'{name}: {"PASS" if rc==0 else "FAIL"} ({results[name]["seconds"]}s)',flush=True)
    if rc:
        break
results['all_passed']=len(results)==len(STEPS) and all(results[k]['exit_code']==0 for k,_,__ in STEPS if k in results)
(ROOT/'LOCAL_CI_RESULTS.json').write_text(json.dumps(results,indent=2)+'\n')
if not results['all_passed']:
    raise SystemExit(1)
