#!/usr/bin/env python3
"""Skill Contract v0.1 validator: JSON Schema + conservative safety policies."""
import argparse
import json
import re
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
SCHEMA = HERE / 'skill_contract_v01' / 'skill-manifest.schema.json'

def validate(manifest, registry=None):
    schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
    errors = [f"schema:{'/'.join(map(str,e.absolute_path)) or '$'}: {e.message}" for e in Draft202012Validator(schema).iter_errors(manifest)]
    if errors:
        return sorted(errors)
    p, ex = manifest['permissions'], manifest['execution']
    if ex['side_effects']:
        if not p['approval_required']:
            errors.append('policy: side effects require approval_required=true')
        if not p['scopes']:
            errors.append('policy: side effects require at least one permission scope')
        if ex['idempotency'] != 'required':
            errors.append('policy: side effects require idempotency=required')
        if ex['mode'] == 'reasoning':
            errors.append('policy: reasoning mode cannot perform side effects')
    if manifest['kind'] == 'knowledge' and (ex['side_effects'] or ex['mode'] != 'reasoning'):
        errors.append('policy: knowledge skills must use reasoning mode without side effects')
    if manifest['skill_id'] in manifest['dependencies']:
        errors.append('dependency: skill cannot depend on itself')
    if registry is not None:
        missing = sorted(set(manifest['dependencies']) - set(registry))
        for dep in missing:
            errors.append(f'dependency: missing {dep}')
        graph = {k: v.get('dependencies', []) for k,v in registry.items()}
        graph[manifest['skill_id']] = manifest['dependencies']
        visiting, visited = set(), set()
        def visit(n):
            if n in visiting:
                errors.append(f'dependency: cycle involving {n}')
                return
            if n in visited: return
            visiting.add(n)
            for d in graph.get(n, []):
                if d in graph: visit(d)
            visiting.remove(n)
            visited.add(n)
        visit(manifest['skill_id'])
    return sorted(set(errors))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('manifest', type=Path)
    ap.add_argument('--registry-dir', type=Path, help='Folder of trusted registered manifest JSON files')
    args=ap.parse_args()
    try:
        manifest=json.loads(args.manifest.read_text(encoding='utf-8'))
        registry=None
        if args.registry_dir:
            registry={}
            for f in sorted(args.registry_dir.glob('*.json')):
                item=json.loads(f.read_text(encoding='utf-8'))
                if item.get('skill_id') in registry: raise ValueError(f'duplicate skill_id: {item["skill_id"]}')
                registry[item['skill_id']]=item
        errors=validate(manifest,registry)
    except (OSError,ValueError,json.JSONDecodeError) as e:
        print(f'ERROR: {e}',file=sys.stderr);return 2
    if errors:
        for e in errors: print('FAIL:',e)
        return 1
    print('PASS: manifest valid under v0.1 schema and policy')
    return 0
if __name__=='__main__':sys.exit(main())
