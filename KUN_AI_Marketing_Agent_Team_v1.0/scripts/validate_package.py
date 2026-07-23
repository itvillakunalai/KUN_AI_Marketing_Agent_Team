#!/usr/bin/env python3
import json, re, sys
from pathlib import Path

ROOT=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
errors=[]

def need(path):
    p=ROOT/path
    if not p.is_file(): errors.append(f"missing {path}")
    return p

manifest=need('.claude-plugin/plugin.json')
if manifest.is_file():
    try:
        m=json.loads(manifest.read_text())
        if not re.fullmatch(r'[a-z0-9-]+',m.get('name','')): errors.append('invalid plugin name')
        if not re.fullmatch(r'\d+\.\d+\.\d+',m.get('version','')): errors.append('invalid semantic version')
    except Exception as e: errors.append(f'invalid manifest: {e}')

skills=list((ROOT/'skills').glob('*/SKILL.md'))
agents=list((ROOT/'agents').glob('*.md'))
if len(skills)!=9: errors.append(f'expected 9 skills, found {len(skills)}')
if len(agents)!=9: errors.append(f'expected 9 agents, found {len(agents)}')

names=set()
for p in skills:
    t=p.read_text(encoding='utf-8')
    if not t.startswith('---\n'): errors.append(f'{p}: missing frontmatter')
    mm=re.search(r'^name:\s*([a-z0-9-]+)\s*$',t,re.M)
    dd=re.search(r'^description:\s*(.+)$',t,re.M)
    if not mm or not dd: errors.append(f'{p}: missing name/description')
    elif mm.group(1) in names: errors.append(f'{p}: duplicate name')
    else: names.add(mm.group(1))

for p in agents:
    t=p.read_text(encoding='utf-8')
    for key in ('name','description','skills'):
        if not re.search(rf'^{key}:',t,re.M): errors.append(f'{p}: missing {key}')

for p in (ROOT/'schemas').glob('*.json'):
    try: json.loads(p.read_text())
    except Exception as e: errors.append(f'{p}: invalid JSON: {e}')
for p in (ROOT/'automation/n8n-templates').glob('*.json'):
    try: json.loads(p.read_text())
    except Exception as e: errors.append(f'{p}: invalid n8n JSON: {e}')

if errors:
    print('\n'.join('ERROR '+x for x in errors)); raise SystemExit(1)
print(f'VALID: 1 plugin, {len(skills)} skills, {len(agents)} agents, schemas and n8n templates')
