import re,sys,base64,json,subprocess,html
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parents[2]/'tools'))
from validate_rt_research_tabs import ROOT,effective_sprites,texture_path,direct_blocks,strip_comments,Image
from report_owb_equipment import read_english
from check_owb_research_pages import named_block
s=effective_sprites()
gui=(ROOT/'interface/countrytechtreeview.gui').read_text(encoding='utf-8-sig')
page=named_block(gui,'containerWindowType','rt_riders_folder')
loc=read_english(sorted((ROOT/'localisation/english').rglob('*.yml')))
art={}
def sprite(k,key):
 art[k]=texture_path(s[key][0][1])
sprite('bg','GFX_rt_riders_page_bg')
sprite('small','GFX_technology_rt_riders_folder_small_unavailable_item_bg')
sprite('big','GFX_technology_unavailable_item_bg')
for c in ['yellow','green','blue','purple']:art[c]=ROOT/f'gfx/interface/owb_baseline/{c}_tiled_research_bg.dds'
pages=[{},{}]
for p in (ROOT/'common/technologies').glob('*.txt'):
 t=strip_comments(p.read_text(encoding='utf-8-sig'))
 if not re.search('rt_riders_folder|fallout_vehicle_folder',t):continue
 vs=dict(re.findall(r'(@\w+)\s*=\s*(\d+)',t))
 for _,body in direct_blocks(t):
  for k,v in direct_blocks(body):
   m=re.search(r'name\s*=\s*(rt_riders_folder|fallout_vehicle_folder)\s+position\s*=\s*\{\s*x\s*=\s*([@\w]+)\s+y\s*=\s*([@\w]+)',v)
   if not m:continue
   ix=int(m[1]=='fallout_vehicle_folder')
   x,y=[int(vs.get(j,j)) for j in [m[3],m[2]]]
   sprite(k,'GFX_'+k+'_medium')
   big=Image.open(art[k]).width>80
   yr=re.search(r'start_year\s*=\s*(\d+)',v)
   dep=dict(direct_blocks(v)).get('dependencies','')
   needs=re.findall(r'(\w+)\s*=\s*1',dep)
   pages[ix][k]=dict(x=x*70+35,y=185+y*70,big=big,label=loc.get(k,k),year=yr[1] if yr else '',links=re.findall(r'leads_to_tech\s*=\s*(\w+)',v),needs=[loc.get(n,n) for n in needs],gated='vehicles_tech_level_' in dep,limited='allow_branch' in v)
print([(len(ps),len(set((d['x'],d['y']) for d in ps.values()))) for ps in pages])
print([(k,d['label'],d['x'],d['y'],d['needs']) for k,d in pages[0].items()])
print([(k,d['x'],d['y']) for k,d in pages[1].items() if d['y']>830])
def convert(item):
 k,p=item
 return k,'data:image/png;base64,'+base64.b64encode(subprocess.check_output(['magick',str(p),'-depth','8','png:-'])).decode()
with ThreadPoolExecutor(6) as pool: imgs=dict(pool.map(convert,art.items()))
def txt(s):return html.escape(s,quote=True)
def panel(i,ps):
 a=['<section id="p%d" class="page">'%i]
 if not i:
  a.append('<div class="wall"></div>')
  for c,x,w in re.findall(r'name = "rt_riders_(yellow|green|blue|purple)" position = \{ x = (\d+) y = 0 \} size = \{ width = (\d+)',page):
   a.append(f'<div class="tier {c}" style="left:{x}px;width:{w}px"></div>')
  for x,y,key in re.findall(r'position = \{ x = (\d+) y = (\d+) \} font = "hoi_24header" text = "(RT_RIDERS_\w+)"',page):
   a.append(f'<strong style="left:{x}px;top:{y}px">{txt(loc[key])}</strong>')
 else:
  a.append('<h1>Vehicles  /  disabled folder</h1><p>Stored study positions on the Riders grid for comparison only. The game has no active window for this layout.</p>')
  for y in sorted(set(d['y'] for d in ps.values())):
   a.append(f'<strong style="left:50px;top:{y-15}px;color:#9eb0bd">Row {(y-185)//70}</strong>')
 a.append('<svg width="2696" height="1300">')
 for k,d in ps.items():
  for to in d['links']:
   if to not in ps:continue
   e=ps[to];x,y,X,Y=d['x'],d['y'],e['x'],e['y']
   a.append(f'<path d="M{x} {y} H{(x+X)//2} V{Y} H{X}" stroke="#0d1317" stroke-width="7" fill="none"/><path d="M{x} {y} H{(x+X)//2} V{Y} H{X}" stroke="#c3b996" stroke-width="3" fill="none"/>')
 a.append('</svg>')
 for k,d in ps.items():
  name=txt(d['label']);big=d['big'];x=d['x'];y=d['y']
  title=txt(d['label']+' Â· '+d['year']+' Â· '+k+(' / Requires '+', '.join(d['needs']) if d['needs'] else '')+(' / Conditional branch' if d['limited'] else ''))
  a.append(f'<div tabindex="0" title="{title}" class="node {"big" if big else "small"} {"limited" if d["limited"] else ""} {"gated" if d["gated"] else ""}" style="left:{x}px;top:{y}px"><img src="{imgs[k]}"><span>{name}</span></div>')
 a.append('</section>')
 return ''.join(a)
css=''.join('.'+('wall' if n=='bg' else n)+'{background-image:url('+imgs[n]+')}' for n in ['bg','small','big'])
css+=''.join('.'+n+'{border:32px solid transparent;border-image:url('+imgs[n]+') 32 fill / 32px repeat}' for n in ['yellow','green','blue','purple'])
doc='''<!doctype html><meta charset="utf-8"><title>990 research layout review</title><style>
*{box-sizing:border-box}body{margin:0;background:#10171d;color:#ede8d7;font:16px Segoe UI,sans-serif}
header{padding:16px 20px;position:sticky;left:0;top:0;z-index:8;background:#18242e}button{cursor:pointer;background:#293a49;color:white;border:1px solid #536470;border-radius:4px;padding:8px 14px;font:inherit;margin-right:8px}button.on{color:#ffe0a2;border-color:#e4b979}aside{margin-top:10px;color:#c0ccd2}#info{margin-top:8px;color:#ffe0a2}main{overflow:auto;height:calc(100vh - 146px)}.page{display:none;position:relative;width:2696px;height:1300px;overflow:hidden;background:#1a2934}.page.current{display:block}.wall,.tier,svg{position:absolute;inset:0}.tier{bottom:0;top:0;background-repeat:repeat}.wall{background-size:cover}strong{position:absolute;font:bold 25px/32px Georgia;color:#f5ebcd;text-shadow:0 2px 3px #000,1px 0 2px black}h1,p{margin:0;position:absolute;left:48px;top:30px}p{top:86px;font-size:23px;color:#cad3d9}
.node{position:absolute;transform:translate(-50%,-50%);background-size:100% 100%;display:flex;align-items:center;justify-content:center;text-shadow:0 1px 2px black;cursor:help}.node:hover,.node:focus{outline:3px solid #fdcd66;z-index:3}.node span{white-space:nowrap;position:absolute;font:bold 15px/20px 'Arial Narrow',Arial;overflow:hidden;text-overflow:ellipsis}.small{width:72px;height:72px}.big{width:183px;height:84px;padding-top:16px}.big span{left:8px;top:2px;max-width:168px}.big img{max-width:174px;max-height:64px}.small span{display:none;top:77px;background:#101820ef;padding:2px 6px;border-radius:3px;max-width:208px}.labels .small span,.small:hover span{display:block}.gates .gated{outline:3px solid #ffab62;box-shadow:0 0 15px #8e3d12}.hide .limited{display:none}.export header{display:none}.export main{height:1300px;overflow:hidden}
'''+css+'''</style><header><button onclick="show(0)">Riders Â· active</button><button onclick="show(1)">Vehicles Â· hidden</button><button onclick="zoom()">Fit / 100%</button><label><input id="labels" type="checkbox" onchange="document.body.classList.toggle('labels')"> Study names</label>ã€€<label><input type="checkbox" onchange="document.body.classList.toggle('hide')"> Hide conditional branches</label>　<label><input type="checkbox" onchange="document.body.classList.toggle('gates')"> Highlight vehicle knowledge requirements</label><aside>Static layout review Â· Neutral cards and approximate connectors. Vehicles is disabled in the live mod. Hover or focus for details. Small-card names are optional annotations.</aside><div id="info">21 Riders studies · 2 conditional · 9 require vehicle knowledge. The disabled Vehicles folder contains another 34 studies.</div></header><main>'''+panel(0,pages[0])+panel(1,pages[1])+'''</main>
<script>let fit=true;function size(){document.querySelectorAll('section').forEach(p=>p.style.zoom=fit?Math.min(innerWidth/2696,1):1)}function zoom(){fit=!fit;size()}function show(i){document.querySelectorAll('section').forEach((p,j)=>{p.classList.toggle('current',i===j);document.querySelectorAll('button')[j].classList.toggle('on',i===j)});document.querySelector('main').scrollTo(0,0)}onresize=size;document.querySelectorAll('.node').forEach(n=>n.onfocus=n.onmouseenter=()=>document.getElementById('info').textContent=n.title);show(location.hash==='#vehicles'?1:0);if(location.hash==='#gates')document.body.classList.add('gates');if(location.hash){fit=false;document.body.classList.add('export');if(location.hash!=='#riders')document.body.classList.add('labels')}size()</script>'''
(out/'review.html').write_text(doc,encoding='utf-8')
