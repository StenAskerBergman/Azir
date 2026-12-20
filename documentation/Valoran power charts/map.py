from pathlib import Path
src=Path('documentation/Ionian graphs/build.py').read_text('utf8')
exec(src.split('trees={}')[0])
import numpy as np
from PIL import Image
states={}; tags=['']; lut=np.zeros(256**3,np.uint8);prov={}
for f in P('history/states').glob('*.txt'):
 s=re.sub('#.*','',f.read_text('utf-8-sig'));t=val(s,'owner')
 if not t:continue
 if t not in tags:tags.append(t)
 states[int(val(s,'id'))]=t
 for p in next(blocks(s,'provinces')).split():prov[int(p)]=tags.index(t)
for l in P('map/definition.csv').read_text('latin1').splitlines():
 if not l:continue
 i,r,g,b=map(int,l.split(';')[:4]);lut[r*65536+g*256+b]=prov.get(i,0)
im=np.asarray(Image.open('E:/Local Repo/Runeterra/Runeterra/map/provinces.bmp').convert('RGB'))
a=lut[im@np.array([65536,256,1],np.uint32)]
for t in 'DEM NOX TAR MRE BLZ GES GWS JKL CQI HLD STO PLY DEL ARB RIJ SKA NOC KLS BLH TOK VAR TGC WAR TRS UZR'.split():
 q=a==tags.index(t) if t in tags else a<0
 nei=set(tags[j] for axis in (0,1) for d in (-1,1) for j in np.unique(a[np.roll(q,d,axis)]))-{t,''}
 f=next(f for f in P('history/countries').glob(t+' -*') if 'Belize' not in f.name)
 s=re.sub('#.*','',f.read_text('utf-8-sig'))
 print(t,','.join(sorted(nei)),val(s,'ruling_party'),re.findall(r'(?:puppet|set_autonomy|add_to_faction|create_faction|promote_character)\s*=.*',s)[:2],re.findall(r'recruit_character\s*=\s*(\w+)',s)[:2],re.findall(r'\bname\s*=\s*"([^"]+)',s)[:1],','.join(loc.get('STATE_'+str(i),str(i)) for i in sorted(states) if states[i]==t)[:55])
