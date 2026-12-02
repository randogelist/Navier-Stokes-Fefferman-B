import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
required = [
    'WORKFLOW_PROVIDER.json', 'README.md', 'GPT.txt',
    'INDEX-WORTHY.txt', 'PROJECT_STATE.json',
    'BRANCH_STATE.json', 'NODES.json', 'BRIDGES.json',
    'SPINE.json', 'REGISTRIES.json', 'EVIDENCE.json',
    'INIT_REPORT.md', 'AGENTS.md'
]
for name in required:
    assert (root / name).is_file(), f'missing required file: {name}'

documents = {}
for path in root.rglob('*.json'):
    documents[path.relative_to(root).as_posix()] = json.loads(path.read_text(encoding='utf-8'))

pin = documents['WORKFLOW_PROVIDER.json']
assert pin['schema'] == 'workflow-provider-pin-v1'
assert pin['repository'] == 'randogelist/workflows-paradise'
assert pin['branch'] == 'main'
assert re.fullmatch(r'[0-9a-f]{40}', pin['commit'])
assert pin['commit'] == '911540d4d2909ed1a99291b609a07e242167a61a'
assert pin['version'] == '1.0.0'
assert pin['sync_status'] == 'PINNED'

project = documents['PROJECT_STATE.json']
branch = documents['BRANCH_STATE.json']
nodes = documents['NODES.json']
bridges = documents['BRIDGES.json']
spine = documents['SPINE.json']
evidence = documents['EVIDENCE.json']

assert project['project_id'] == 'NSE_FEFFERMAN_B_0001'
assert project['structural_phase'] == 'SPINE_CONSTRUCTION'
assert project['active_spine'] is None
assert project['status'] == 'OPEN'
assert branch['branch'] == 'main'
assert branch['role'] == 'MAIN'
assert branch['active_scope'] == project['project_id']
assert branch['evidence_status'] == 'NONE'
assert nodes['nodes'] == []
assert bridges['bridges'] == []
assert spine['active_spine'] is None
assert spine['sealed'] is False
assert evidence['evidence_status'] == 'NONE'

counters = [
    'source_candidates', 'netcup_work_passes',
    'trigger_ready_candidates', 'netcup_final_passes',
    'ci_published_binaries', 'frozen_unconditional_bridges',
    'spine_fragments_verified', 'spines_sealed'
]
assert all(evidence[key] == 0 for key in counters)

print('DOWNSTREAM_STATIC_VALIDATION=PASS')
print(f"WORKFLOW_PROVIDER_COMMIT={pin['commit']}")
print('EVIDENCE_PROMOTION=NONE')
print('LEAN_EXECUTION=NONE')
