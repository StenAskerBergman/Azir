"""Exercise the proposed heavy and command models in a separate diagnostic tree."""
from pathlib import Path
import shutil,re,os,subprocess,sys
from prepare_candidates import models,stage
if "command_victorious" in Path("gfx/models/rt_machinery/rt_support_animations.asset").read_text():
 raise SystemExit("These rows are already installed. Use verify_live.py.")
here=Path(__file__).resolve().parent
root=Path.cwd()
sandbox=here/'preview_mod'
for path in ['common/technologies/owb_tech_robotics.txt','common/units/owb_robots.txt','interface/owb_creature_research.gfx','interface/rt_machinery_support.gfx','interface/rt_machinery_unique.gfx','gfx/models/owbentity/owb_robot_units.asset','localisation/english/owb_robots_l_english.yml','localisation/english/owb_creature_research_l_english.yml','interface/countrytechtreeview.gui',*map(str,Path('common/units/equipment').glob('owb_arm_*robot_eq.txt'))]:
 p=sandbox/path;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,p)
for folder in ['gfx/interface/techtree/rt_machinery','gfx/models/rt_machinery']:
 shutil.copytree(folder,sandbox/folder,dirs_exist_ok=True)
stage=stage.resolve()
os.chdir(sandbox)
def read(p):return Path(p).read_bytes().decode().replace('\r\n','\n')
def put(p,s):
 p=Path(p)
 if b'\r\n' in p.read_bytes():s=s.replace('\n','\r\n')
 p.write_bytes(s.encode())
def block(s,k):return re.search(r'(?ms)^\t'+k+r' = \{.*?^\t\}',s)[0]
p='common/units/owb_robots.txt';s=read(p)
for k in ['cnc_robot','cnc_robot_2','cnc_robot_3']:
 b=block(s,k)
 s=s.replace(b,b.replace('sprite = support_robot','sprite = cnc_robot\n\t\ttransport = cnc_robot_equipment'))
put(p,s)
p='common/units/equipment/owb_arm_cnc_robot_eq.txt';s=read(p)
for i in [1,2,3]:
 b=block(s,'cnc_robot_equipment_'+str(i))
 s=s.replace(b,b.replace('visual_level = 0','visual_level = '+str(i)))
put(p,s)
p='gfx/models/owbentity/owb_robot_units.asset';s=read(p)
template=re.search(r'(?ms)^entity = \{\s+name = "support_robot_4_entity".*?^\}',s)[0]
arts='interface/owb_creature_research.gfx';g=read(arts)
supp='interface/rt_machinery_support.gfx';extra=read(supp).rstrip()[:-1]
tl='localisation/english/owb_creature_research_l_english.yml';t=read(tl)
el='localisation/english/owb_robots_l_english.yml';e=read(el)
names=['Steel Blitzcrank','Riot Blitzcrank','Timeless Blitzcrank','Red Relay Blitzcrank','Blue Relay Blitzcrank','Command Blitzcrank']
desc=['Steel plating lets this dockside lifter shoulder debris and open a route for the column.','A reinforced patrol chassis leads the advance through crowded industrial districts.','The largest frame in the heavy column bears the enamel and gilded fittings of a veteran company.','The red signal crew keeps its company together in the smoke.','Blue relay crews pass orders between companies on the march.','A jade and gold command frame coordinates the signals of an entire division.']
for index,key in enumerate(models):
 unit='combat_robot' if index<3 else 'cnc_robot'
 tech=['robot_lifter_equipment_tech','robot_sentry_bot_equipment_tech_1','robot_sentry_bot_equipment_tech_2','robot_command_equipment_tech_1','robot_command_equipment_tech_2','robot_command_equipment_tech_3'][index]
 model=unit+'_equipment_'+str(index%3+1)
 level=[0,3,4,1,2,3][index]
 for suffix in ['_'+str(level)]+([''] if index in [0,3] else []):
  ent=unit+suffix+'_entity'
  body=template.replace('support_robot_4_entity',ent).replace('rt_blitzcrank_', 'rt_'+key+'_').replace('rt_machinery_blitzcrank_', 'rt_machinery_'+key+'_')
  s,n=re.subn(r'(?ms)^entity = \{\s+name = "'+ent+r'".*?^\}',lambda m:body,s)
  if not n:s+='\n'+body+'\n'
 for suffix in ['.mesh','.dds','_attack.anim','_idle.anim','_move.anim']:
  shutil.copyfile(stage/(key+suffix),Path('gfx/models/rt_machinery')/(key+suffix))
 tex='gfx/interface/techtree/rt_machinery/'+key+'.dds'
 shutil.copyfile(stage/(key+'_icon.dds'),tex)
 g,n=re.subn('(name = "GFX_'+tech+r'_medium"\s+texturefile = )"[^"]+"',lambda m:m[1]+'"'+tex+'"',g)
 assert n==1
 extra+='\tspriteType = { name = "GFX_'+model+'_medium" texturefile = "'+tex+'" alwaystransparent = yes }\n'
 def label(text,k,v):
  text,n=re.subn('(?m)^( +'+k+':0 )".*"$',lambda m:m[1]+'"'+v+'"',text)
  assert n==1,k
  return text
 t=label(label(t,tech,names[index]),tech+'_desc',desc[index])
 e=label(label(label(e,model,names[index]),model+'_short',names[index]),model+'_desc',desc[index])
put(p,s);put(arts,g);put(supp,extra+'}\n');put(tl,t);put(el,e)
for script in ['bind.py','voices.py','verify.py','check_audio.py','ledger.py']:
 code=(here/script).read_text().replace('for k in keys + special_keys +','for k in '+repr(list(models))+' + keys + special_keys +')
 target=sandbox/script;target.write_text(code)
 env=os.environ.copy();env['PYTHONPATH']=str(here)+os.pathsep+env.get('PYTHONPATH','')
 subprocess.run([sys.executable,'-B',str(target)],env=env,check=True)

