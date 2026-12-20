"""Read-only opening simulation in an isolated index and object directory.

This checks ownership, capitals and deployment locations, not native behavior,
faction progression, character validity, equipment, localisation, or graphics.
It does not stage in the user's index or change the working files.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
TAGS = 'BKT DAV FOC FRT ICC LFR MGT NBC NTA RSW STP SWF VLR AVA WIN URS FRO'.split()
CHANGED_STATES = {241,243,244,245,247,248,249,251,252,254,257,258,259,261,262,270,271,274,275,276,277,278,313}
NEW_HISTORIES = set('BKT FOC LFR MGT NTA VLR'.split())
OOB_CHANGES = set(TAGS) - {'URS'}

def run(args, *, env=None, data=None):
    return subprocess.check_output(['git', *args], cwd=ROOT, env=env, input=data)

def head(path):
    return run(['show', 'HEAD:' + path])

def main():
    original_head = run(['rev-parse', 'HEAD']).decode().strip()
    obj = Path(run(['rev-parse', '--git-path', 'objects']).decode().strip()).resolve()
    # Keep diagnostics for inspection; never recursively remove any directory.
    directory = Path(tempfile.mkdtemp(prefix='azir-freljord-index-', dir=tempfile.gettempdir())).resolve()
    assert directory.parent == Path(tempfile.gettempdir()).resolve()
    objects = directory / 'objects'
    (objects / 'info').mkdir(parents=True)
    (objects / 'pack').mkdir()
    env = os.environ.copy()
    env.update(GIT_INDEX_FILE=str(directory / 'index'), GIT_OBJECT_DIRECTORY=str(objects),
               GIT_ALTERNATE_OBJECT_DIRECTORIES=str(obj))
    run(['read-tree', original_head], env=env)
    blobs = {}
    for path in (ROOT / 'history/states').glob('*.txt'):
        try: number = int(path.name.split('-')[0])
        except ValueError: continue
        if number in CHANGED_STATES: blobs[path.relative_to(ROOT).as_posix()] = path.read_bytes()
    assert len(blobs) == 23
    for tag in TAGS:
        history, = (ROOT / 'history/countries').glob(tag + ' -*')
        hpath = history.relative_to(ROOT).as_posix()
        if tag in NEW_HISTORIES: blobs[hpath] = history.read_bytes()
        if tag in OOB_CHANGES:
            path = ROOT / 'history/units' / (tag + '.txt')
            blobs[path.relative_to(ROOT).as_posix()] = path.read_bytes()
    # Preserve the committed non-opening parts of these shared histories.
    replacements = {
      'history/countries/AVA - Avarosa.txt': (b'recruit_character = AVA_tryndamere', b'# Tryndamere leads NBC at the 990 start.'),
      'history/countries/FRO - Frostguard.txt': (b'recruit_character = FRO_trundle', b'# Trundle leads FRT at the 990 start.'),
      'history/countries/RSW - Red Snow.txt': (b'oob = "SWF"', b'oob = "RSW"'),
    }
    for path, (old, new) in replacements.items():
        data = head(path)
        assert data.count(old) == 1, path
        blobs[path] = data.replace(old, new, 1)
    # The FOC history recruits this named character, whose definition is not in HEAD.
    path = 'common/characters/FOC.txt'
    blobs[path] = (ROOT / path).read_bytes()
    for path, data in blobs.items():
        oid = run(['hash-object', '-w', '--stdin'], env=env, data=data).decode().strip()
        run(['update-index', '--add', '--cacheinfo', '100644', oid, path], env=env)
        assert run(['show', ':' + path], env=env) == data
    # Obtain all staged state files via one batched object read.
    files = run(['ls-files', '-z', '--', 'history/states'], env=env).decode().split('\0')
    paths = [p for p in files if p.endswith('.txt') and '/' not in p[len('history/states/'):]]
    response = run(['cat-file', '--batch'], env=env, data=''.join(':'+p+'\n' for p in paths).encode())
    offset = 0; owners = {}; provinces = {}
    for path in paths:
        end = response.index(b'\n', offset); header = response[offset:end].split(); assert len(header) == 3, (path, header)
        size = int(header[2]); data = response[end+1:end+1+size].decode('utf-8-sig'); offset = end+size+2
        text = re.sub(r'#.*', '', data)
        if not text.strip(): continue
        state = int(re.search(r'\bid\s*=\s*(\d+)', text)[1]); owner, = re.findall(r'\bowner\s*=\s*(\w+)', text)
        assert state not in owners, (path, state); owners[state] = owner
        for province in re.search(r'\bprovinces\s*=\s*{([^}]*)}', text)[1].split():
            assert province not in provinces, (path, province); provinces[province] = owner
    assert set(owners) == set(range(1,314)), len(owners)
    counts = {}; capital_errors = []; deployment_errors = []
    for tag in TAGS:
        path, = (ROOT / 'history/countries').glob(tag + ' -*')
        h = run(['show', ':' + path.relative_to(ROOT).as_posix()], env=env).decode('utf-8-sig')
        h = re.sub(r'#.*', '', h); cap = int(re.search(r'\bcapital\s*=\s*(\d+)', h)[1])
        if owners.get(cap) != tag: capital_errors.append([tag,cap,owners.get(cap)])
        oob = re.search(r'\boob\s*=\s*"?(\w+)', h)[1]
        army = run(['show', ':history/units/' + oob + '.txt'], env=env).decode('utf-8-sig')
        locations = re.findall(r'\blocation\s*=\s*(\d+)', re.sub(r'#.*', '', army))
        counts[tag] = len(locations)
        deployment_errors.extend([tag, n, provinces.get(n)] for n in locations if provinces.get(n) != tag)
    assert not capital_errors, capital_errors
    assert not deployment_errors, deployment_errors
    assert sum(counts.values()) == 73, counts
    assert run(['rev-parse','HEAD']).decode().strip() == original_head, 'HEAD changed during simulation'
    report = {'head': original_head, 'index': str(directory / 'index'), 'object_directory': str(objects),
       'candidate_paths': sorted(blobs), 'candidate_path_count': len(blobs), 'state_count': len(owners),
       'division_count': sum(counts.values()), 'divisions_by_country': counts,
       'capital_errors': capital_errors, 'deployment_errors': deployment_errors,
       'limitations': ['Character/portrait validity, generic leader creation, technology and equipment not verified.',
                       'Faction membership, focus selection, Union, localization, gameplay and multiplayer not verified.',
                       'Live input files may have changed concurrently; this records candidate blobs only.',
                       'States 255, 256, 260 and 272 use HEAD, preserving unreviewed changes.']}
    target = directory / 'report.json'; target.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print('PASS 313 staged states, 17 capitals, 73 on-owner deployments; candidate paths:',len(blobs))
    print('REPORT', target)

if __name__ == '__main__': main()
