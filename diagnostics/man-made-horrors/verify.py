from inspect_models import *
import numpy as np,re
out=Path('gfx/models/rt_machinery')
a=Path('gfx/models/owbentity/owb_robot_units.asset').read_text()
g=(out/'rt_support.gfx').read_text()
sprites=''.join(Path('interface/'+f+'.gfx').read_text() for f in ('owb_creature_research','rt_machinery_support'))
loc=''.join(Path('localisation/english/owb_'+f+'_l_english.yml').read_text(encoding='utf-8-sig') for f in ('robots','creature_research'))
def blocks(p):return dict(re.findall(r'(?ms)^\t(\w+) = \{(.*?)^\t\}',Path(p).read_text()))
t=blocks('common/technologies/owb_tech_robotics.txt')
e=blocks('common/units/equipment/owb_arm_support_robot_eq.txt')
def name(k):return re.findall('(?m)^ +'+k+':0 "([^"]+)"',loc)
def sprite(k):
 paths=re.findall('name = "GFX_'+k+r'_medium"\s+texturefile = "([^"]+)"',sprites)
 assert len(paths)==1 and Path(paths[0]).stat().st_size==31328,k
 return paths[0]
levels=set()
for k,v in t.items():
 m=re.search(r'enable_equipments = \{\s*(support_robot_\w+)',v)
 if not m:continue
 model=m[1];i=int(re.search(r'visual_level = (\d+)',e[model])[1])
 if i>8:continue
 assert name(k)==name(model)==name(model+'_short') and len(name(k))==1
 assert sprite(k)==sprite(model)
 assert ('robotics_tech_level_'+('tribal' if i==0 else 'settler' if i in (1,2,5,6) else 'scientific')+' = 1') in v
 if i:
  other=re.search(r'xor = \{\s*(\w+)',v)[1]
  assert k in t[other]
 asset=re.search('name = "support_robot_'+str(i)+r'_entity"\s+pdxmesh = "rt_(\w+)_mesh"',a)[1]
 assert 'rt_'+asset+'_mesh' in g and (out/(asset+'.mesh')).exists()
 print(i,name(k)[0],asset)
 levels.add(i)
assert levels==set(range(9))
for p in out.glob('*.mesh'):
 obj=pdx.read_meshfile(str(p)).find('object')[0];m=obj[0];j=len(obj.find('skeleton'));assert j<=50
 for key in ['diff','n','spec']:assert (out/m.find('material').get(key)[0]).is_file()
 skin=m.find('skin');assert np.allclose(np.array(skin.get('w')).reshape(-1,4).sum(1),1)
 assert max(skin.get('ix'))<j
 for clip in ['idle','move','attack']:
  anim=pdx.read_meshfile(str(out/(p.stem+'_'+clip+'.anim')))
  info=anim.find('info');assert len(info)==j==info.get('j')[0]
  assert [b.tag for b in info]==[b.tag for b in obj.find('skeleton')]
  for k,n in [('t',3),('q',4)]:
   data=anim.find('samples').get(k);assert len(data)==(j-1)*info.get('sa')[0]*n and np.isfinite(data).all()
 print(p.stem,j)
# The six existing Unique slots must be individually flag-gated.
sprites+=Path('interface/rt_machinery_unique.gfx').read_text()
gui=Path('interface/countrytechtreeview.gui').read_text()
for group in ('security','super_heavy'):
 e.update(blocks('common/units/equipment/owb_arm_'+group+'_robot_eq.txt'))
unique={k:v for k,v in t.items() if re.search(r'y = @Col_1[01] ',v)}
assert len(unique)==6
flags=set()
for k,v in unique.items():
 flag,=re.findall(r'has_country_flag = (rt_unique_\w+)',v)
 assert flag not in flags and name(flag+'_tt')
 flags.add(flag)
 assert 'dependencies =' not in v and 'xor =' not in v
 assert not any('leads_to_tech = '+k in src for src in t.values())
 assert gui.count('name = "'+k+'_tree"')==1
 model=re.search(r'enable_equipments = \{\s*(\w+)',v)[1]
 unit=re.search(r'enable_subunits = \{\s*(\w+)',v)[1]
 lvl=re.search(r'visual_level = (\d+)',e[model])[1]
 assert name(k)==name(model)==name(model+'_short') and len(name(k))==1
 assert sprite(k)==sprite(model) and Path(sprite(k)).stem==flag[10:]
 ent=unit+'_'+lvl+'_entity'
 asset=re.search('name = "'+ent+r'"\s+pdxmesh = "rt_(\w+)_mesh"',a)[1]
 assert asset==flag[10:] and 'rt_'+asset+'_mesh' in g
 assert (out/(asset+'.mesh')).is_file()
 print(name(k)[0],flag,ent)
