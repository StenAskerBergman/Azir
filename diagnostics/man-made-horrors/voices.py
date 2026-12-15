"""Install indexed voice recordings as non-repeating unit action cues."""
from pathlib import Path
import csv,hashlib,math,re
import numpy as np
from scipy.signal import resample_poly
import soundfile as sf
root=Path('E:/Downloads/League Universe/Audio Quotes')
archive=root/'Blitzcrank/Wiki Audio/index.csv'
records=list(csv.DictReader(archive.open(encoding='utf-8-sig')))
assert len(records)==len({r['name'] for r in records})==276
sources={}
for r in records:
 p=Path(r['path'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
 assert sf.info(p).frames>0
 sources[p.stem]=p
for p in (root/'Zac/Voice').glob('*.ogg'):sources[p.stem]=p
dest=Path('sound/rt_machinery');dest.mkdir(exist_ok=True,parents=True)
clips={};fx={};ledger=[]
def install(stem):
 name='rt_bz_'+stem.lower()
 if name in clips:return name
 path=sources[stem];samples,rate=sf.read(path,always_2d=True)
 samples=samples.mean(axis=1)
 gcd=math.gcd(rate,44100)
 signal=resample_poly(samples,44100//gcd,rate//gcd)
 assert np.isfinite(signal).all() and abs(signal).max()>0.01
 signal/=max(1.,abs(signal).max()/0.97)
 wav=dest/(stem+'.wav')
 sf.write(wav,signal,44100,subtype='PCM_16')
 clips[name]='sound = { name = "'+name+'" file = "rt_machinery/'+wav.name+'" always_load = no }'
 return name
def effect(id,choice):
 if id in fx:return
 refs=' '.join('sound = "'+install(stem)+'"' for stem in choice)
 fx[id]='soundeffect = {\n name = "'+id+'"\n falloff = "falloff_100"\n sounds = { '+refs+' }\n max_audible = 1\n max_audible_behaviour = fail\n is3d = yes\n volume = 0.32\n}'
 ledger.append([id,' | '.join(choice)])
p=Path('gfx/models/owbentity/owb_robot_units.asset')
text=p.read_bytes().decode().replace('\r\n','\n')
def bind(m):
 body=m[0]
 if 'pdxmesh = "rt_' not in body:return body
 unit=re.search('name = "(.*?)"',body)[1]
 key=re.search('pdxmesh = "rt_(.*?)_mesh"',body)[1]
 if unit=='support_robot_0_entity':key='chassis'
 line={'lancer_paragon':'LancerParagon','lancer_rogue':'LancerRogue'}.get(key,'Original')
 champ='Zac' if 'zac' in key else 'Blitzcrank'
 prefix=champ+'_'+line+'_'
 states=[]
 for action in ['move','attack']:
  choices=sorted(x for x in sources if x.startswith(prefix+action.title()+'_'))
  assert choices
  if champ=='Zac':
   rank=['zac_pink','zac_orange','zac_honey','zac','special_weapon_zac'].index(key)
   choices=choices[rank::5]
  elif line=='Original' and key!='blitzcrank':
   rank=['chassis','rustiest','rustier','rusty','iblitzcrank','victorious_blitzcrank','witchs_brew','steel_blitzcrank','riot_blitzcrank','timeless_victorious_blitzcrank','red_blitzcrank','blue_blitzcrank','command_victorious'].index(key)
   combos=[(i,j) for i in range(len(choices)) for j in range(i+1,len(choices))]
   pair=combos[rank%len(combos)]
   choices=[choices[i] for i in pair]
   if rank>=len(combos):choices.append(prefix+action.title()+'_4')
  if key=='riot_blitzcrank':choices.append('Blitzcrank_Riot_SFX_W_Cast' if action=='move' else 'Blitzcrank_Riot_SFX_E_Active')
  id='rt_machinery_'+key+'_'+action
  effect(id,choices)
  states.append(f'\tstate = {{ name = "{action}" animation = "{action}" looping = no next_state = "rt_{action}_loop" animation_blend_time = 0.2\n\t\tevent = {{ time = 0.0 node = "joint0" sound = {{ soundeffect = "{id}" }} }}\n\t}}')
  states.append(f'\tstate = {{ name = "rt_{action}_loop" animation = "{action}" looping = yes }}')
 for state,clip in [('retreat','move'),('defend','attack'),('support','attack')]:
  states.append(f'\tstate = {{ name = "{state}" animation = "{clip}" animation_blend_time = 0.2 }}')
 return body[:body.index('\tstate = { name = "move"')]+'\n'.join(states)+'\n}'
new=re.sub(r'(?ms)^entity = \{.*?^\}',bind,text)
assert new.count('{')==new.count('}')
if b'\r\n' in p.read_bytes():new=new.replace('\n','\r\n')
p.write_bytes(new.encode())
def voice_category(effects):
 return 'category = {\n    name = "Voices"\n    soundeffects = {\n        '+'\n        '.join(effects)+'\n    }\n}\n\n'
Path('sound/rt_machinery.asset').write_text(voice_category(fx)+'\n'.join(clips.values())+'\n\n'+'\n'.join(fx.values())+'\n')
with Path(__file__).with_name('voice_pools.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Effect','Source recordings']);w.writerows(ledger)
print(len(clips),'PCM clips',len(fx),'effects',len(records),'page recordings checked')


