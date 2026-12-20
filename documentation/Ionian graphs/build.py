import re,json,pathlib,collections,html
P=pathlib.Path
out=P(__file__).parent
loc={}
for f in P('localisation/english').rglob('*.yml'):
 for k,v in re.findall(r'^\s*([\w.]+):\d*\s*"(.+)"',f.read_text('utf-8-sig',errors='replace'),re.M):loc[k]=v
def blocks(s,key):
 for m in re.finditer(r'(?<!\w)'+key+r'\s*=\s*\{',s):
  n=1
  for i in range(m.end(),len(s)):
   n+=(s[i]=='{')-(s[i]=='}')
   if not n:break
  assert not n
  yield s[m.end():i].strip()
def val(s,k):return next(iter(re.findall(r'\b'+k+r'\s*=\s*([\w.-]+)',s)),None)
trees={};D={};shared=[]
for tag in 'ION BHL HJO SXN ZHY NIO'.split():
 f=next(P('common/national_focus').glob(tag+'*.txt'))
 raw=f.read_text('utf-8-sig')
 s=re.sub('#[^\n]*',lambda m:' '*len(m[0]),raw)
 for t in blocks(s,'focus_tree'):
  trees[val(t,'id')]=([val(b,'id') for b in blocks(t,'focus')],re.findall(r'shared_focus\s*=\s*(\w+)',t))
 for kind in ['focus','shared_focus','joint_focus']:
  for b in blocks(s,kind):
   k=val(b,'id')
   if kind!='focus':shared.append(k)
   def links(q):return [re.findall(r'focus\s*=\s*(\w+)',v) for v in blocks(b,q)]
   assert k not in D
   D[k]=dict(k=k,t=loc.get(k,k),d=loc.get(k+'_desc',''),p=links('prerequisite'),e=sum(links('mutually_exclusive'),[]),x=int(val(b,'x')),y=int(val(b,'y')),r=val(b,'relative_position_id'),b=b,f=str(f),l=s[:s.index(b)].count('\n')+1)
for name,(ids,roots) in trees.items():
 ids.extend(roots)
 for i in ids:
  ids.extend(j for j in shared if j not in ids and any(i in a for a in D[j]['p']))
 print(name,len(ids),set(j for i in ids for j in sum(D[i]['p'],[])+D[i]['e'] if j not in ids))
print('missing',set(D)-set(sum([i for i,r in trees.values()],[])))
for n,(k,a) in enumerate(D.items()):
 a['n']=n
 print(n,','.join(str(D[i]['n'] if 'n' in D[i] else list(D).index(i)) for i in sum(a['p'],[])),a['t'], ' '.join(next(blocks(a['b'],'completion_reward'),'').split())[:100] if a['e'] else '')

A=list(D.values())

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
for face,font in [('R','arial'),('B','arialbd')]:fm.registerFont(TTFont(face,'C:/Windows/Fonts/'+font+'.ttf'))
notes=[]
for line in (out/'notes.txt').read_text('utf8').splitlines():
 n,v=line.split(' ',1);assert int(n)==len(notes)
 notes+=v.split('|')
assert len(notes)==len(A)==444
pages=[]
def section(country,*rows):
 for title,ids in rows:
  seq=[]
  for s in ids.split():
   r=list(map(int,s.split('-')));seq+=list(range(r[0],r[-1]+1))
  pages.append((country,title,seq))
section('Five provinces',('Charter, exercises and correspondence','136 191-193 163-171'),('Relief, warning bells and the keepers','172-185'),('Congress and the terms of union','186-190'))
section('Placidium',('The council and Bahrl’s hearing','135 137-144'),('Spirit Road and coastal policy','145-156'),('The orders and the Golden Demon inquiry','157-162'))
section('Navori',('Four claims to power','10 17 25 33 11-16'),('Irelia and the four provincial replies','18-24'),('Brotherhood mobilization and the Order’s network','26-32 34-39'),('Tribal agreements, Wuju and Fae’lor','0-9 47-48'),('Kinkou wards and civilian recovery','40-46 49-54'),('Three accounts of the war','55-67'),('Shojin, the crossing and the safe houses','68-79'),('Kayn and the four constitutional settlements','80-96'),('The reconstruction budget','97-102'))
section('Bahrl',('Shelters, the watch and the elders','194-207'),('Wuju and the Epool watch','208-220'),('Frontier claims and four settlements','221-233'),('Doran’s craft and the evacuation routes','234-243'))
section('Houhjo',('Island defense and the two councils','244-257'),('Ferry accounts and the ports','258-268'),('Pallas, the covenant and household safety','269-283'),('Four mandates and the search for survivors','284-295'))
section('Shon-Xan',('The moot and its constituencies','296-308'),('Highland supply, Darha and the refuge','309-323'),('The Order, Vlonqo and the public inquiry','324-338'),('Five mandates and the village patrols','339-347'),('Water rights and sanctuary','348-354'))
section('Zhyun',('Provincial defense, trade and testimony','355-367'),('Wardens, island works and the armories','368-383'),('The inquiry and the independent court','384-400'),('Five governments and the appeals process','401-413'))
section('Noxian Ionia',('Occupation, production and the garrison','414-420 442-443'),('Four governments and the imperial campaign','421-432'),('Petitions and their settlements','433-441'))
section('Legacy Council',('Recruitment policy and the quinlons','103-115'),('Four constitutions and reconstruction','116-128'),('Rebuilding public services','129-134'))
for i,(c,t,v) in reversed(list(enumerate(pages))):
 if len(v)>15:
  cut={80:5,368:8,384:8}[v[0]]
  pages[i:i+1]=[(c,{80:'Kayn and the crossing',368:'Wardens and public works',384:'Kinkou, Yánléi and the payment trail'}[v[0]],v[:cut]),(c,{80:'Constitutional settlements',368:'Groves, ports and armories',384:'The independent court'}[v[0]],v[cut:])]
order=sum([v for c,t,v in pages],[])
assert sorted(order)==list(range(444))
pg={n:i for i,(_,_,v) in enumerate(pages,2) for n in v}
def num(n):return '%03d'%(order.index(n)+1)
def ix(k):return D[k]['n']
def choices(n):return sorted([ix(k) for k in A[n]['e']],key=order.index)
def span(c):
 p=[i for i,(cc,t,v) in enumerate(pages,2) if c==cc];return f'{min(p)}–{max(p)}'
countries=['Navori','Bahrl','Houhjo','Shon-Xan','Zhyun','Noxian Ionia','Legacy Council']
names=list(trees)
routes={}
for country,j in zip(countries,[0,2,3,4,5,6,1]):
 ids=trees[names[j]][0]
 parts=[country]+(['Five provinces'] if j not in [1,6] else [])+(['Placidium'] if j in [0,1] else [])
 assert set(map(ix,ids))=={n for c,t,v in pages if c in parts for n in v}
 routes[country]=(len(ids),parts)
for n in order:
 assert all(n in choices(m) for m in choices(n))
 assert all(order.index(ix(k))<order.index(n) for k in sum(A[n]['p'],[])),n
W,H=landscape(A4)
pdf=out/'Ionia.pdf'
g=Canvas(str(pdf),pagesize=(W,H))
g.setTitle('Ionia | National focus trees and event timeline')
def txt(x,y,s,w=750,z=11,b=False):
 f='B' if b else 'R'
 z=min(z,w*1.0/max(1,fm.stringWidth(s,f,1)))
 if z<8:print('small',round(z,1),s)
 g.setFont(f,z);g.drawString(x,y,s)
def head(label,title,sub):
 p=g.getPageNumber();g.bookmarkPage(str(p));g.addOutlineEntry(label+'  /  '+title,str(p))
 txt(32,554,'AZIR    /    IONIA     •     990                         '+label.upper(),690,10,1)
 txt(748,554,f'{p:02}   /   {len(pages)+2:02}',66,10,1)
 txt(32,521,title,775,23,1);txt(32,500,sub,778,11)
 g.setLineWidth(.7);g.line(32,488,810,488);g.line(32,45,810,45)
def foot(s):
 txt(32,28,s,778,9.5);g.showPage()
def link(x,y,w,h,p):g.linkRect('',str(p),(x,y,x+w,y+h),relative=0,thickness=0)
head('Field guide','Ionian national focus trees','Six country trees and the alternate Council start. Each row gives the complete set of pages for that country.')
for x,s in [(32,'COUNTRY'),(215,'FOCUSES'),(315,'LOCAL TREE'),(461,'SHARED PROVINCIAL TREE'),(674,'PLACIDIUM TREE')]:txt(x,464,s,180,9,1)
for j,(c,(count,parts)) in enumerate(routes.items()):
 y=431-j*34
 txt(32,y,c,175,14,1);txt(215,y,str(count),70,13)
 for x,k in zip([315,461,674],[c,'Five provinces','Placidium']):
  txt(x,y,span(k) if k in parts else '—',100,13,1)
  if k in parts:link(x,y-5,85,22,int(span(k).split('–')[0]))
 g.line(32,y-10,810,y-10)
txt(32,189,'Reading the graph',450,16,1)
for j,s in enumerate(['Follow arrows down each sheet. Every numbered box is a focus. The same number always refers to the same focus.',
'Requires lists every incoming link. A slash means OR. A plus means AND. ‘To p.’ points to later branches.',
'Excludes lists every direct lockout in both directions. Each alternative’s line explains its purpose or main trade-off.',
'Other conditions can still apply, including control of territory, characters, event answers and war status. Rewards are summarized.',
'Navori starts with the provincial flag. The legacy Council is a separate tree for ION. Noxian Ionia has its own occupation tree.']):
 txt(32,164-20*j,s,777,11)
txt(32,60,'Event timeline    /    page '+str(len(pages)+2),400,11,1);link(32,55,240,20,len(pages)+2)
foot('Source    Azir local checkout    /    common/national_focus, English localisation, history, on_actions and events     •     444 unique focuses')
for page,(c,t,v) in enumerate(pages,2):
 sub={'Five provinces':'Shared by Navori, Bahrl, Houhjo, Shon-Xan and Zhyun.','Placidium':'Shared by Navori and the legacy Council.'}.get(c)
 if not sub:sub='Complete tree    /    '+'     +     '.join(k+'  '+span(k) for k in routes[c][1])
 if v[0]==186:sub='Both final proposals also require league authorization and an eligible joint partner. Our Own Seal alone cannot open them.'
 if v[0]==433:sub='Reunification blocks both other petitions. The compact and independence do not directly exclude each other.'
 head(c,t,sub)
 for x,s in [(33,'LINKS'),(114,'FOCUS'),(425,'REQUIRES     / = OR     + = AND'),(666,'EXCLUDES')]:txt(x,472,s,220,9,1)
 dy=min(60,406/len(v));Y={n:462-(j+.5)*dy for j,n in enumerate(v)}
 edges=[(ix(k),n) for n in v for k in sum(A[n]['p'],[]) if ix(k) in v]
 lanes=[]
 for u,n in sorted(edges,key=lambda pair:Y[pair[0]]-Y[pair[1]]):
  top,bot=Y[u]-3,Y[n]+3
  lane=next((i for i,l in enumerate(lanes) if all(b>top or a<bot for a,b in l)),len(lanes))
  if lane==len(lanes):lanes.append([])
  lanes[lane].append((top,bot))
 for i,l in enumerate(lanes):
  x=104-(i+1)*65/max(1,len(lanes))
  for top,bot in l:
   g.setLineWidth(.8);g.line(108,top,x,top);g.line(x,top,x,bot);g.line(x,bot,108,bot)
   g.line(103,bot+2,108,bot);g.line(103,bot-2,108,bot)
 for n in v:
  a=A[n];y=Y[n];h=min(23,dy-5)
  g.setLineWidth(1.35 if choices(n) else .65);g.rect(108,y-h/2,36,h)
  txt(115,y-3.5,num(n),26,10.5,1)
  txt(154,y+2,a['t'],259,11,1)
  txt(154,y-10,notes[n],505,10.3)
  onward=sorted(set(pg[m] for m in order if pg[m]!=page and a['k'] in sum(A[m]['p'],[])))
  if onward:
   txt(666,y-10,'To p. '+', '.join(map(str,onward)),143,9)
   if len(onward)==1:link(666,y-12,80,10,onward[0])
  def ref(i):return num(i)+(f' p{pg[i]}' if pg[i]!=page else '')
  groups=[' / '.join(ref(ix(k)) for k in r) for r in a['p']]
  req=' + '.join('('+r+')' if len(groups)>1 and '/' in r else r for r in groups)
  txt(425,y+2,req or 'Start',232,10)
  txt(666,y+2,'  '.join(ref(i) for i in choices(n)) or '—',143,10,1)
  for x,w,items in [(425,232,[ix(k) for k in sum(a['p'],[])]),(666,143,choices(n))]:
   q=set(pg[i] for i in items)
   if len(q)==1 and page not in q:link(x,y,w,11,q.pop())
  g.setLineWidth(.25);g.line(153,y-dy/2,810,y-dy/2)
 if v[0]==186:
  txt(108,123,'Many Provinces, One Homeland shows a tooltip. A Vote on Union adds 25 political power and shows a tooltip.',690,11,1)
  txt(108,102,'Neither completion reward directly merges the countries. The two focuses have no mutual exclusion.',690,11)
 foot('Source    '+P(A[v[0]]['f']).name+'      /      Heavy boxes mark exclusive choices. Numbers refer to focuses throughout the guide.')
head('Campaign reference','Event timeline','Each delay starts at the trigger on its own row. Separate chains can overlap. Choices and territorial conditions can prevent an event.')
for x,s in [(32,'WHEN'),(161,'STARTING POINT'),(436,'SCRIPTED RESULT')]:txt(x,465,s,260,9,1)
rows=[
('1 Jan 990','Startup with the required flags and states','Noxus establishes its subject in Noxian Ionia if eligible.'),
('On completion',num(414)+'   Accounts of the Occupation','Noxian Ionia receives The Outstanding Claims.'),
('On completion',num(288)+'   Lanterns for the Displaced','Houhjo opens the search for displaced families.'),
('On completion',num(406)+'   Hear the Appeals Unmasked','Zhyun checks for Kennen before calling the hearing event.'),
('On completion',num(186)+'   The Ionian Congress','The provinces reach the congress event before choosing terms.'),
('+1 day','Navori starts the invasion alarm chain','Eligible provinces receive An Address for the Morning Ferry.'),
('+7 days',num(315)+'   A Letter Home, paid option','For 10 political power, Shon-Xan sends The Sealed Roll to ION.'),
('+12 days',num(48)+' / '+num(115)+'   Reports from Fae’lor','Both routes trigger the Families from Fae’lor event.'),
('+14 days',num(225)+'   Bahrl sends a passage petition','The Petition Expires checks whether the offer is still open.'),
('+14 days',num(1)+' / '+num(112)+'   Hills survey or quinlon map','A Gate in the Vastayan Hills opens the next hearing.'),
('+14 days',num(2)+'   Nature’s Retreat in Navori','A Trial at Nature’s Retreat follows the survey.'),
('+21 days',num(113)+'   A Second Current in the legacy tree','The same trial follows the legacy survey a week later.'),
('+21 days',num(160)+'   Golden Demon inquiry, after the decision','What the Records Can Bear reviews the evidence.'),
('+120 days','Extension vote in the Navori mandate chain','An active extension lapses and rotation replaces requisition.'),
('+180 days','Original authorization of reprisals','Rotation returns if the mandate is active and unextended.'),
('Daily check','Noxus attacks ION under the coastal conditions','The Second Crossing can fire once the conditions hold.'),
('Weekly check','Noxian Ionia meets the harbour conditions','The Harbour Books of Fae’lor can fire once.')]
g.line(137,449,137,69)
for i,(when,start,end) in enumerate(rows):
 y=440-i*23
 g.setFillGray(1);g.rect(134,y+1,6,6,fill=1);g.setFillGray(0)
 for x,s,w,b in [(32,when,98,1),(161,start,266,0),(436,end,374,0)]:txt(x,y,s,w,10.6,b)
foot('Selected scripted events    /    Timers run independently. The 120-day extension supersedes the original 180-day deadline if active.')
g.save()
import pymupdf as mu
doc=mu.open(pdf)
assert len(doc)==len(pages)+2
for i,p in enumerate(doc):
 assert abs(p.rect.width-W)<.01 and abs(p.rect.height-H)<.01
 assert not p.get_images()
 for w in p.get_text('words'):assert w[0]>25 and w[2]<816 and w[1]>20 and w[3]<575,w
 if 0<i<len(doc)-1:
  text=' '.join(p.get_text().split())
  for n in pages[i-1][2]:
   assert A[n]['t'] in text and notes[n] in text,(n,A[n]['t'])
print(len(doc),sum(len(p.get_links()) for p in doc),min(s['size'] for p in doc for b in p.get_text('dict')['blocks'] for l in b['lines'] for s in l['spans']))

