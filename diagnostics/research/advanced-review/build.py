import re,sys,base64,json,subprocess,html
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parents[2]/'tools'))
from validate_rt_research_tabs import ROOT,effective_sprites,texture_path,direct_blocks,strip_comments
from report_owb_equipment import read_english
s=effective_sprites()
loc=read_english(sorted((ROOT/'localisation/english').rglob('*.yml')))
art={}
def sprite(k,key):art[k]=texture_path(s[key][0][1])
for k,key in dict(bg='rt_riders_page_bg',levels='owb_infantry_tech_bg',small='technology_rt_riders_folder_small_unavailable_item_bg',big='technology_unavailable_item_bg',done='technology_rt_riders_folder_small_researched_item_bg',fuel='fuel_silos_medium',engine='motorisation_vehicle_tech_medium',low='vehicles_tech_level_tribal_medium',mid='vehicles_tech_level_settler_medium',high='vehicles_tech_level_scientific_medium',adv='tools_tech_level_advanced_medium').items():sprite(k,'GFX_'+key)
tiers=['Basic','Intermediate','Advanced','Sophisticated','Unique']
for tier in tiers:sprite(tier,'GFX_rt_infantry_tier_'+tier.lower()+'_accent')
nodes={}
for p in (ROOT/'common/technologies').glob('*.txt'):
 t=strip_comments(p.read_text(encoding='utf-8-sig'))
 if 'rt_riders_folder' not in t:continue
 for _,body in direct_blocks(t):
  for k,v in direct_blocks(body):
   m=re.search(r'name\s*=\s*rt_riders_folder\s+position\s*=\s*\{\s*x\s*=\s*(\d+)\s+y\s*=\s*(\d+)',v)
   if not m:continue
   row,col=int(m[1]),int(m[2])
   if col==36:col=48
   if row>=9:row-=1
   if row>=10:
    row+=6
    col={8:8,11:11,14:14,17:17,20:20,23:23,26:38}[col]
   sprite(k,'GFX_'+k+'_medium')
   dep=dict(direct_blocks(v)).get('dependencies','')
   note='Existing Riders study. '+('Branch visibility depends on country access. ' if 'allow_branch' in v else '')
   if 'vehicles_tech_level' in dep:note+='Today this needs vehicle knowledge. Proposed access follows the column shown.'
   nodes[k]=dict(x=col*70+35,y=185+row*70,label=loc[k],note=note,links=re.findall(r'leads_to_tech\s*=\s*(\w+)',v),wide=k in ['basic_supply_transport_tech','armored_supply_transport_tech','trains_supply_transport_tech'],fuel=False)
assert len(nodes)==21
# Keep the six existing basic / intermediate logistics studies on the left.
def add(k,col,row,label,note,links='',fuel=False,wide=True):
 if k not in art:sprite(k,'GFX_'+k+'_medium')
 nodes[k]=dict(x=col*70+35,y=185+row*70,label=label,note=note,links=links.split(),wide=wide,fuel=fuel)
cycle='light_motorized_equipment_vehicle_tech_1'
carriage='light_motorized_equipment_vehicle_tech_2'
wagon='heavy_motorized_equipment_vehicle_tech_1'
carrier='heavy_motorized_equipment_vehicle_tech_3'
police='sp_armored_motorized_military_police_tech'
siege='tank_equipment_vehicle_tech_1'
add('fuel',22,12,'Fuel Depots','Proposed preparation study. Connect storage and delivery to the existing fuel economy. No free oil or daily fuel grant.','engine',wide=False)
add('engine',25,12,'Motor Workshops','Proposed gateway. Requires Advanced Vehicle access. Open both light and freight branches instead of the current either-or choice.',cycle+' '+wagon,wide=False)
add(cycle,28,10,'Mechanical Cycle I','Cycle family fuel stat 0.5. The existing constabulary requires 20. No separate cycle battalion is assumed.',police,True)
add(police,31,10,'Constabulary','Mounted Constabulary. Keep the existing military engineering project and DLC condition. The cycle supplies this unit.',fuel=True,wide=False)
add(wagon,28,12,'Steam Freight I','Freight wagon fuel stat 0.3. Keep animal wagons in a separate, fuel-free role.',carriage+' '+siege,True)
add(carriage,31,12,'Mech. Carriage I','Carriage fuel stat 0.3. Road transport, separate from the scout car. Requires fuel.','armored_car1 '+carrier,True)
add('armored_car1',34,10,'Scout Car I','Scout car fuel stat 0.8. Keep the existing La Résistance requirement and the reconnaissance equipment family.',fuel=True)
add(carrier,38,12,'Steam Carrier I','Carrier family fuel stat 2.4. Sophisticated access, 40 carriers per mechanized battalion. Check throughput under fuel shortages.',fuel=True)
add(siege,34,14,'Light Siege I','Compact steam engine module adds 2 fuel consumption. Keep armour prerequisites and standard designs with and without No Step Back. Fuel is required in both cases.',fuel=True)
assert len(set((v['x'],v['y']) for v in nodes.values()))==len(nodes)
def convert(item):
 k,p=item
 return k,'data:image/png;base64,'+base64.b64encode(subprocess.check_output(['magick',str(p),'-depth','8','png:-'])).decode()
with ThreadPoolExecutor(6) as pool: imgs=dict(pool.map(convert,art.items()))
def txt(s):return html.escape(s,quote=True)
def box(x,y,w,h,cls,body='',extra=''):
 return f'<div class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {extra}>{body}</div>'
def line(x,y,X,Y):
 turn=(x+X)//2
 return f'<path d="M{x} {y} H{turn} V{Y} H{X}"/>'
def svg(w,h,lines):
 return f'<svg width="{w}" height="{h}"><g stroke="#0c1419" stroke-width="8" fill="none">{lines}</g><g stroke="#d4c491" stroke-width="3" fill="none">{lines}</g></svg>'
def band(x,w,h,n,y=0):
 return box(x,y,w,h,'band '+n)+box(x+6,y+24,w-12,44,'tier',n)
def node(x,y,key,label,note,wide=False,cls=''):
 if key in ['adv','high']:cls+=' '+key
 caption={'armored_supply_transport_tech':'Armored Caravans','trains_supply_transport_tech':'Train Caravans','basic_supply_upgrade_tech_2':'Improved Storage','basic_supply_upgrade_tech_4':'Depot Network','railways_upgrade_tech_3':'Prefabricated Roads'}.get(key,label)
 if key in loc and loc[key]!=label:note=loc[key]+' · '+note
 if key=='basic_supply_upgrade_tech_4':note='Proposed short caption for Computer Management Network. '+note

 w,h=(183,84) if wide else (72,72)
 return box(x-w//2,y-h//2,w,h,'node '+('big ' if wide else 'small ')+cls,'<img src="'+imgs[key]+'"><span>'+txt(caption)+'</span>',f'tabindex="0" data-info="{txt(label+"  ·  "+note)}" aria-label="{txt(label)}"')
w,h=3536,1580
parts=[box(0,0,w,h,'wall bg')]
edges=[460,735,1715,2555,3235,3535]
for i,tier in enumerate(tiers):parts.append(band(edges[i],edges[i+1]-edges[i],h,tier))
for i,name in enumerate(['Light Cavalry','Riding Equipment','Mounted Infantry','Mounted Warfare','Heavy Cavalry','Scouts & Patrols','Road Transport','Siege Engines','Logistics','Roads & Bridges']):
 parts.append(box(48,165+140*i,395,45,'row',name))
for y in [811,1236]:
 parts.append(box(35,y,3460,2,'rule'))
parts.append(box(48,44,360,45,'title','RIDERS'))
lines=''
for k,d in nodes.items():
 for dest in d['links']:
  if dest in nodes:
   e=nodes[dest]
   if dest==siege:
    lines+=f'<path d="M{d["x"]} {d["y"]} V{e["y"]} H{e["x"]}"/>'
   else:lines+=line(d['x'],d['y'],e['x'],e['y'])
parts.append(svg(w,h,lines))
for k,d in nodes.items():
 cls=('burn ' if d['fuel'] else '')+('motor ' if 810<d['y']<1236 and k!='fuel' else '')+('late' if k==carrier or (d['y']>1236 and d['x']>2555) else '')
 parts.append(node(d['x'],d['y'],k,d['label'],d['note'],d['wide'],cls))
parts.append(box(46,1520,3420,42,'foot','LAYOUT PROPOSAL　 /　 Gold drops mark equipment that uses fuel.  Lines show suggested progression.  Country and project requirements still apply.'))
riders=''.join(parts)
w2,h2=2510,1190
levels=[box(0,0,w2,h2,'wall levels')]
groups=[['Infantry','Support','Special Forces','Armored Infantry','Vehicles','Machinery','Creatures'],['Aircraft','Naval Vessels','Industry','Electronics','Construction','Exploitation']]
for j,names in enumerate(groups):
 start=20+1245*j
 for i,tier in enumerate(tiers[:4]):levels.append(band(start+300+225*i,225,1095,tier,0))
 for r,name in enumerate(names):
  y=157+r*140
  if name=='Vehicles':levels.append(box(start+2,y-59,1190,115,'selection'))
  levels.append(box(start+20,y-18,275,45,'row',name))
  xs=[start+412+i*225 for i in range(4)]
  levels.append(svg(w2,h2,line(xs[0],y,xs[-1],y)))
  for i,key in enumerate(['low','mid','adv','high']):
   title=tiers[i]
   status='Existing access tier.'
   if i==2:status='Existing Advanced tier.' if name in ['Industry','Construction'] else 'Proposed country reward. No opening grant.'
   if name=='Vehicles' and i==2:status='Proposed vehicles_tech_level_advanced. A country flag would issue this reward once. It opens research, without granting units, designs or fuel.'
   levels.append(node(xs[i],y,key,['I','II','III','IV'][i],name+' / '+title+' · '+status,False,('reward r'+str(i) if name=='Vehicles' else 'reward')+(' new' if i==2 and name not in ['Industry','Construction'] else '' )))
levels.append(box(38,1125,2420,44,'foot','TECH LEVELS　 /　 Cyan outlines mark proposed Advanced rewards.  Industry and Construction already have Advanced.  Unique studies stay country-specific.'))
css=''.join('.'+k+'{background-image:url('+imgs[k]+')}' for k in ['bg','levels','big','small']+tiers)
css+='.reward.earned{background-image:url('+imgs['done']+')}'
doc=(out/'template.html').read_text(encoding='utf-8').replace('@@CSS@@',css).replace('@@RIDERS@@',riders).replace('@@LEVELS@@',''.join(levels))
(out/'proposal.html').write_text(doc,encoding='utf-8')
