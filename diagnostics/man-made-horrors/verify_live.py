"""Verify the live research to equipment, sprite, entity, animation and sound chain."""
from ledger import *
from inspect_models import pdx
import numpy as np
from itertools import chain
from collections import defaultdict
from pathlib import Path
import struct
models=Path('gfx/models/rt_machinery')
animations=txt(models/'rt_support_animations.asset')
effects=dict(re.findall(r'(?ms)^soundeffect = \{\s+name = "(\w+)"(.*?)^\}',audio))
wav=dict(re.findall(r'sound = \{ name = "(\w+)" file = "([^"]+)"',audio))
hashes=defaultdict(set)
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def single(regex,s):
 matches=re.findall(regex,s)
 assert len(matches)==1,(regex,matches)
 return matches[0]
for row in rows:
 tech,label,model,unit,level,ent,mesh,icon,cues=row[:9]
 assert row[-2]=='linked' and ent==unit+'_'+level+'_entity',row
 assert value(units[unit],'transport')==unit+'_equipment'
 assert '<' not in label
 data=Path(icon).read_bytes()
 assert data[:4]==b'DDS ' and struct.unpack_from('<II',data,12)==(60,130) and len(data)==31328
 assert max(data[131::4])==255 and min(data[131::4])==0
 hashes['icons'].add(digest(icon))
 block=single(r'(?s)pdxmesh = \{\s*name = "'+mesh+r'"(.*?)\n  \}',meshes)
 path=Path(single(r'file = "([^"]+)"',block));hashes['meshes'].add(digest(path))
 obj=pdx.read_meshfile(str(path)).find('object')[0];m=obj.find('mesh');skel=obj.find('skeleton')
 hashes['materials'].add(digest(models/m.find('material').get('diff')[0]))
 P=np.array(m.get('p')).reshape(-1,3);T=np.array(m.get('tri')).reshape(-1,3)
 assert np.isfinite(P).all() and T.min()>=0 and T.max()<len(P) and np.ptp(P[:,1])>15
 assert len(m.get('u0'))==len(P)*2 and len(m.get('ta'))==len(P)*4
 skin=m.find('skin')
 indices=np.array(skin.get('ix'));weights=np.array(skin.get('w'))
 assert len(weights)==len(indices)==4*len(P) and indices[weights>0].min()>=0 and indices.max()<len(skel)
 assert np.isfinite(weights).all() and weights.min()>=-1e-6
 body=entities[ent]
 assert skel[0].tag=='joint0'
 for action in ['idle','move','attack']:
  clip=single(r'id = "'+action+r'" type = "(\w+)"',block)
  anim=models/single(r'name = "'+clip+r'" file = "([^"]+)"',animations)
  assert f'name = "{action}" animation = "{action}"' in body
  hashes['animations'].add(digest(anim))
  if action=='idle':continue
  fx=single(r'soundeffect = "(rt_machinery_\w+_'+action+')"',body)
  paths=[Path('sound')/wav[k] for k in re.findall(r'sound = "(\w+)"',effects[fx])]
  hashes[action+' pools'].add(tuple(sorted(digest(p) for p in paths)))
  assert all(('Zac' in p.name)==('Zac' in label) for p in paths)
for k,v in hashes.items():print(k,len(v))
for k in ('icons','meshes','materials','move pools','attack pools'):assert len(hashes[k])==21,k
for u in ['cnc_robot','cnc_robot_2','cnc_robot_3']:
 assert value(units[u],'sprite')=='cnc_robot' and value(units[u],'transport')=='cnc_robot_equipment'
assert len(rows)==len(set(r[5] for r in rows))==21
print('21 independent bindings. Native selection and playback require observation.')
# The tier grants unlock research access only. The six Unique projects each
# require their own country flag, independent of the tier technologies.
tiers = {'robotics_tech_level_'+k for k in ('tribal','settler','scientific')}
ordinary = {k for k,v in t.items() if any(level in v for level in tiers)}
gates = [single(r'has_country_flag = (rt_unique_\w+)',v)
         for k,v in t.items() if 'rt_unique_' in v]
assert len(ordinary)==28 and len(set(gates))==len(gates)==6
for tag in ('PLT','ZAU'):
 country, = Path('history/countries').glob(tag+' - *.txt')
 history = re.sub(r'#.*','',txt(country))
 grants = re.findall(r'set_technology\s*=\s*\{([^}]*)\}',history)
 learned = re.findall(r'(\w+)\s*=\s*1\b',' '.join(grants))
 assert all(learned.count(level)==1 for level in tiers),tag
 assert not set(learned).intersection(t) and 'rt_unique_' not in history,tag
 print(tag,'all three regular tiers, no free projects or Unique flags')
