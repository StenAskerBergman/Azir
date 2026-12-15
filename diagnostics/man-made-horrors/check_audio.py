from pathlib import Path
import re,wave,hashlib
a=Path('gfx/models/owbentity/owb_robot_units.asset').read_text()
s=Path('sound/rt_machinery.asset').read_text()
sounds=dict(re.findall(r'sound = \{ name = "(\w+)" file = "([^"]+)"',s))
effects=dict(re.findall(r'(?ms)^soundeffect = \{\s+name = "(\w+)"(.*?)^\}',s))
assert len(effects)==s.count('soundeffect = {')
assert len(sounds)==s.count('sound = { name')
assert set(effects)==set(re.findall(r'soundeffect = "(rt_machinery_\w+)"',a))
assert set(sounds)==set(re.findall(r'sound = "(rt_bz_\w+)"',s))
for name,path in sounds.items():
 with wave.open(str(Path('sound')/path)) as w:
  assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(44100,1,2)
  assert w.getnframes()>4410 and any(w.readframes(w.getnframes()))
for unit,b in re.findall(r'(?ms)^entity = \{\s+name = "(\w+)"(.*?)^\}',a):
 if 'pdxmesh = "rt_' not in b:continue
 for action in ('move','attack'):
  assert 'next_state = "rt_'+action+'_loop"' in b
  assert 'name = "rt_'+action+'_loop"' in b
  fx,=re.findall(r'soundeffect = "(rt_machinery_\w+_'+action+')"',b)
  assert fx in effects and 'node = "joint0"' in b
  assert all(('_'+action+'_') in x or '_sfx_' in x for x in re.findall(r'sound = "(\w+)"',effects[fx]))
print(len(sounds),'sound files',len(effects),'effects',len({hashlib.sha256((Path('sound')/path).read_bytes()).digest() for path in sounds.values()}),'unique WAVs')

category,=re.findall(r'category = \{\s+name = "Voices"\s+soundeffects = \{([^}]+)\}',s)
assert sorted(category.split())==sorted(effects)
print('All 42 action effects assigned once to Voices.')
