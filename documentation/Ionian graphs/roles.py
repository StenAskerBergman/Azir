from pathlib import Path
src=Path(__file__).with_name('build.py').read_text('utf8')
exec(src.split('pdf=out')[0])
import pymupdf as mu
fm.registerFont(TTFont('T','C:/Windows/Fonts/georgia.ttf'))
fm.registerFont(TTFont('I','C:/Windows/Fonts/georgiai.ttf'))
W,H=A4
path=out/'Ionia - Political role sheets.pdf'
g=Canvas(str(path),pagesize=A4)
g.setTitle('Ionia in 990 | Political role sheets')
g.setAuthor('Azir • Campaign companion')
g.setViewerPreference('PrintScaling','None')
m=39;w=W-2*m
def draw(t,y,size=12,font='R',x=m,width=w):
 size=min(size,width/fm.stringWidth(t,font,1))
 assert size>=8.4,(t,size)
 g.setFont(font,size);g.drawString(x,y,t)
def wrap(t,f,z,limit=w):
 lines=['']
 for word in t.split():
  a=(lines[-1]+' '+word).strip()
  if fm.stringWidth(a,f,z)>limit:lines.append(word)
  else:lines[-1]=a
 return lines
def rule(y,lw=.6):
 g.setLineWidth(lw);g.line(m,y,W-m,y)
def para(t,y,z,f='T',lead=1.38,offset=0):
 for a in wrap(t,f,z,w-offset):
  draw(a,y,z,f,m+offset,w-offset);y-=z*lead
 return y
data=iter((out/'roles.txt').read_text('utf8').splitlines())
alltext=[];used=set()
for header in data:
 if header.startswith('#'):
  c=header[2:];first=True
  continue
 ids,title,view,lore=header.split('|')
 n=len(alltext)+1
 ids=list(map(int,ids.split()));used.update(ids)
 k=names[0 if c=='Ionian Congress' else [0,2,3,4,5,6][countries.index(c)]]
 assert all(A[i]['k'] in trees[k][0] and A[i]['d'] for i in ids)
 statement,*parts=[next(data) for _ in range(6)]
 alltext.append([statement,*parts])
 if first:g.bookmarkPage(c);g.addOutlineEntry(c,c);first=False
 g.bookmarkPage(str(n));g.addOutlineEntry(title+'   /   '+view,str(n),1)
 draw(f'IONIA    /    990         •         {c.upper()}',795,11,'B',width=410)
 draw(f'{n:02}    /    42',795,10,'B',W-99,60)
 rule(782,1.3)
 draw(title,741,30,'T')
 draw(view.upper(),715,12,'B')
 assert para(statement,675,17,'I',1.22)>620,statement
 top=610
 labels=['What I carry into the room','What I intend to do','Where my opponents have a point','Where I draw the line']
 for z in [13.5,13.25,13,12.75,12.5,12.25,12]:
  lengths=[len(wrap(t,'T',z)) for t in parts[:4]]
  space=(top-220-sum(lengths)*z*1.30-4*18)/3
  if space>=9:break
 assert space>=9
 y=top
 for j,(label,t) in enumerate(zip(labels,parts)):
  draw(label.upper(),y,10,'B')
  y=para(t,y-20,z,'T',1.30)-min(35,space)+2
 rule(206,1.1)
 draw('IMAGINED DILEMMA     /     ANSWER IN CHARACTER',186,10,'B')
 z2=next(z for z in [14.5,14,13.5,13,12.5,12] if len(wrap(parts[-1],'I',z))<=3)
 para(parts[-1],160,z2,'I',1.22)
 rule(101)
 draw('AZIR FOCUSES    /    '+ '   •   '.join(A[i]['t'] for i in ids),82,10,'B')
 url='https://universe.leagueoflegends.com/en_US/'+('region/ionia/' if lore=='ionia' else 'story/champion/'+lore+'/')
 name={'ionia':'Ionia','masteryi':'Master Yi','leblanc':'LeBlanc'}.get(lore,lore.title())
 draw('Lore background    /    Riot, Universe of League of Legends    /    '+name,62,9.5,'R')
 g.linkURL(url,(m,59,W-m,73),relative=0,thickness=0)
 draw('Original roleplay for Azir’s 990 setting. The voice and private convictions are interpretations.',43,9.5,'R')
 print('sheet',n,title,z,round(space,1))
 g.showPage()
g.save()
doc=mu.open(path)
assert len(doc)==42
for i,p in enumerate(doc):
 assert not p.get_images() and len(p.get_links())==1
 assert all(32<x[0] and x[2]<W-32 and 29<x[1] and x[3]<H-30 for x in p.get_text('words'))
 s=' '.join(p.get_text().split())
 for t in alltext[i]:assert t in s,(i,t)
print('checked',len(doc),'pages',len(used),'focus references')

