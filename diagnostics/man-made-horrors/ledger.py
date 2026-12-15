"""Audit the current equipment consumers, independent of the model export list."""
from pathlib import Path
import re,csv,hashlib
from collections import Counter
here=Path(__file__).parent
def txt(p):return Path(p).read_text(encoding='utf-8-sig')
def blocks(s):return dict(re.findall(r'(?ms)^\t(\w+) = \{(.*?)^\t\}',s))
def value(s,k):
 m=re.search(r'(?m)^\s*'+k+r'\s*=\s*"?([\w.]+)',s)
 return m[1] if m else ''
t=blocks(txt('common/technologies/owb_tech_robotics.txt'))
e={}
for f in Path('common/units/equipment').glob('owb_arm_*robot_eq.txt'):e.update(blocks(txt(f).lstrip()))
units=blocks(txt('common/units/owb_robots.txt'))
entities=dict(re.findall(r'(?ms)^entity = \{\s+name = "(\w+)"(.*?)^\}',txt('gfx/models/owbentity/owb_robot_units.asset')))
art=dict(re.findall(r'name = "GFX_(\w+)_medium"\s+texturefile = "([^"]+)"','\n'.join(txt(f) for f in Path('interface').glob('*.gfx')),re.I))
loc=dict(re.findall(r'(?m)^ +(\w+):0 "([^"]*)"',txt('localisation/english/owb_creature_research_l_english.yml')))
audio=txt('sound/rt_machinery.asset')
meshes=txt('gfx/models/rt_machinery/rt_support.gfx')
rows=[]
for k,v in t.items():
 m=re.search(r'enable_equipments = \{\s*(\w+)',v)
 if not m:continue
 model=m[1];eq=e[model];arch=value(eq,'archetype');stats=eq+'\n'+e[arch]
 unit=arch.removesuffix('_equipment')
 assert arch in units[unit]
 sprite=value(units[unit],'sprite');level=value(eq,'visual_level')
 entity=sprite+'_'+level+'_entity'
 if entity not in entities:entity=sprite+'_entity'
 body=entities.get(entity,'')
 mesh=value(body,'pdxmesh');icon=art.get(k,'');cues=re.findall(r'soundeffect = "(rt_machinery_\w+)"',body)
 check=bool(icon and Path(icon).is_file() and 'rt_machinery/' in icon and art.get(model)==icon and mesh.startswith('rt_') and mesh in meshes and len(cues)==2 and all(x in audio for x in cues))
 if unit=='cnc_robot' and sprite=='support_robot':check=False
 rows.append([k,loc[k],model,unit,level,entity,mesh,icon,' | '.join(cues),*[value(stats,x) for x in ('defense','breakthrough','build_cost_ic')],'linked' if check else 'pending','unverified'])
assert len(rows)==21 and len({r[2] for r in rows})==21
with (here/'equipment.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Technology','Name','Model ID','Unit','Visual level','Entity','Mesh binding','Sprite file','Voice events','Defense','Breakthrough','IC','Static chain','In game']);w.writerows(rows)
print(Counter(r[-2] for r in rows))
for r in rows:
 if r[-2]=='pending':print(r[1],r[3],r[5],r[6])

