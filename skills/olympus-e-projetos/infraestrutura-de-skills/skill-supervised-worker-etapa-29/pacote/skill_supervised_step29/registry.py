#!/usr/bin/env python3
"""Immutable, local, versioned skill registry (no execution or installation)."""
import argparse
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path
from validate_manifest import validate

SEMVER = re.compile(r'^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z.-]+))?$')

def version_key(v):
    m=SEMVER.fullmatch(v)
    if not m: raise ValueError('invalid version')
    major,minor,patch,pre=m.groups()
    if pre is None: return (int(major),int(minor),int(patch),1,())
    parts=[]
    for p in pre.split('.'):
        if not p or (p.isdigit() and len(p)>1 and p[0]=='0'): raise ValueError('invalid prerelease')
        parts.append((0,int(p)) if p.isdigit() else (1,p))
    return (int(major),int(minor),int(patch),0,tuple(parts))

def canonical(obj):return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def digest(obj):return hashlib.sha256(canonical(obj)).hexdigest()

def read_registry(root):
    root=Path(root)
    records={}
    for p in sorted(root.glob('*/*.json')):
        obj=json.loads(p.read_text(encoding='utf-8'))
        key=(obj['skill_id'],obj['version'])
        if key in records:raise ValueError('duplicate registry version')
        if p.parent.name != obj['skill_id'] or p.stem != obj['version']:raise ValueError('manifest path mismatch')
        records[key]=obj
    return records

def resolve(records,roots,pins=None):
    """Resolve exact versions, default highest stable. Pins are skill_id -> exact version."""
    pins=pins or {}; chosen={}; visiting=set(); order=[]
    def pick(sid):
        candidates=[v for s,v in records if s==sid]
        if not candidates:raise ValueError(f'missing dependency: {sid}')
        if sid in pins:
            if pins[sid] not in candidates:raise ValueError(f'unavailable pinned version: {sid}@{pins[sid]}')
            return pins[sid]
        stable=[v for v in candidates if '-' not in v]
        if not stable:raise ValueError(f'no stable version for {sid}; pin a prerelease explicitly')
        return max(stable,key=version_key)
    def walk(sid):
        if sid in visiting:raise ValueError(f'dependency cycle: {sid}')
        v=pick(sid)
        if sid in chosen:
            if chosen[sid]!=v:raise ValueError(f'version conflict: {sid}')
            return
        visiting.add(sid)
        obj=records[(sid,v)]
        for dep in obj['dependencies']:walk(dep)
        visiting.remove(sid)
        chosen[sid]=v;order.append(sid)
    for sid in roots:walk(sid)
    return {'lock_version':1,'skills':[{'skill_id':sid,'version':chosen[sid],'sha256':digest(records[(sid,chosen[sid])])} for sid in order]}

def register(root,manifest):
    root=Path(root)
    records=read_registry(root)
    sid,ver=manifest.get('skill_id'),manifest.get('version')
    errors=validate(manifest)
    if errors:raise ValueError('; '.join(errors))
    version_key(ver)
    if (sid,ver) in records:
        if digest(records[(sid,ver)])==digest(manifest):return 'unchanged'
        raise ValueError('immutable version conflict: bump version')
    # Validate all dependencies exist, using the same deterministic resolver as lock creation.
    candidate=dict(records);candidate[(sid,ver)]=manifest
    resolve(candidate,[sid],{sid:ver})
    target=root/sid/f'{ver}.json';target.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix='.pending-',dir=target.parent)
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(canonical(manifest)+b'\n');f.flush();os.fsync(f.fileno())
        # Exclusive create prevents replacing an existing version, including concurrent writers.
        os.link(tmp,target)
    except FileExistsError:
        raise ValueError('version already registered concurrently')
    finally:
        os.unlink(tmp)
    return 'registered'

def verify_lock(records,lock):
    for item in lock['skills']:
        key=item['skill_id'],item['version']
        if key not in records or digest(records[key])!=item['sha256']:
            raise ValueError(f'lock mismatch: {key}')
    roots=[x['skill_id'] for x in lock['skills']]
    pins={x['skill_id']:x['version'] for x in lock['skills']}
    if resolve(records,roots,pins)!=lock:raise ValueError('lock dependency/order mismatch')
    return True

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--registry',type=Path,default=Path('registry_data'))
    sub=ap.add_subparsers(dest='command',required=True)
    a=sub.add_parser('add');a.add_argument('manifest',type=Path)
    l=sub.add_parser('lock');l.add_argument('skills',nargs='+');l.add_argument('--pin',action='append',default=[]);l.add_argument('--output',type=Path)
    v=sub.add_parser('verify');v.add_argument('lockfile',type=Path)
    args=ap.parse_args()
    if args.command=='add':print(register(args.registry,json.loads(args.manifest.read_text(encoding='utf-8'))))
    elif args.command=='lock':
        pins=dict(x.split('@',1) for x in args.pin)
        lock=resolve(read_registry(args.registry),args.skills,pins)
        if args.output:args.output.write_text(json.dumps(lock,indent=2)+'\n',encoding='utf-8')
        else:print(json.dumps(lock,indent=2))
    else:
        verify_lock(read_registry(args.registry),json.loads(args.lockfile.read_text(encoding='utf-8')))
        print('PASS: lockfile verified')
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,json.JSONDecodeError) as exc:
        ap_msg=f'ERROR: {exc}';print(ap_msg);raise SystemExit(1)
