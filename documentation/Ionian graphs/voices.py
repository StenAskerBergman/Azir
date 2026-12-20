from pathlib import Path
exec(Path(__file__).with_name('build.py').read_text('utf8').split('pdf=out')[0])
import pymupdf as mu
path=out/'Ionia - Whose story.pdf'
g=Canvas(str(path),pagesize=(W,H))
g.setTitle('Ionia • Whose story?')
def write(x,y,s,w,size=12,b=False):
 f='B' if b else 'R'
 z=min(size,w/fm.stringWidth(s,f,1))
 if z<9:print('small',round(z,1),s)
 g.setFont(f,z);g.drawString(x,y,s)
def head(c,s):
 g.bookmarkPage(c);g.addOutlineEntry(c,c)
 write(33,552,'IONIA     /     WHOSE STORY?                                        990',620,10,1)
 write(762,552,f'0{g.getPageNumber()}   /  07',60,10,1)
 write(33,516,c,775,26,1);write(33,491,s,775,14)
 g.setLineWidth(1.2);g.line(33,478,809,478)
def page(c,s,rows,q):
 head(c,s)
 for x,label in [(33,'FOCUS'),(280,'WHO DRIVES IT'),(478,'WHOSE VIEW COMES THROUGH')]:write(x,457,label,320,10,1)
 for j,(n,who,lens,detail) in enumerate(rows):
  y=429-j*46
  write(33,y,A[n]['t'],220,12.5,1)
  write(280,y,who,174,12,1)
  write(478,y,lens,330,12.5,1)
  write(478,y-15,detail,330,11.5)
  for x in (259,456):
   g.setLineWidth(.9);g.line(x,y+3,x+12,y+3);g.line(x+8,y+7,x+12,y+3);g.line(x+8,y-1,x+12,y+3)
  g.setLineWidth(.35);g.line(33,y-23,809,y-23)
 write(33,66,'WHO ELSE COULD TELL THIS STORY?',280,10,1)
 write(33,39,q,775,15,1)
 g.showPage()
page('Navori   /   The cost of speaking for Ionia','The assembly speaks in orders and petitions. The personal stories follow people who must live with those orders.',[
(17,'Irelia and the assembly','The provinces weighing a promise','Each can say no without losing land or troops.'),
(56,'Irelia','Irelia sees her own name on an order','A knot she taught children now carries authority.'),
(60,'Darha','Karma remembers the ship she sank','She would save those people again. She misses the voices.'),
(66,'A Brotherhood captain','A hardliner afraid of losing his men','He can defend conscription and still stop a murder.'),
(74,'Shen','A guardian choosing whom to save','He holds the rope while a spirit keeps calling names.'),
(76,'Zed','A survivor who distrusts delay','He remembers what a night of deliberation cost a village.'),
(80,'Kayn asks Zed','An apprentice who wants to teach','Kayn wants pupils of his own. Zed must decide whether to trust him.'),
(94,'The hill villages','Xayah speaks on a limited mandate','The villages still decide who may enter their paths.')],
'What would the child who learned Irelia’s knot think it meant when it appeared on an order?')
page('Bahrl   /   Who gets to read the names?','The council hears evidence. Families, teachers and veterans disagree over what it entitles the watch to do.',[
(194,'Town representatives','Households waiting across a border','The council hears people still looking for relatives.'),
(197,'Town stewards','Civilians guarding a promise of shelter','Local defense can coexist with sealed household records.'),
(198,'The common command','Officers trying to respond in time','The register could tell a commander where people are.'),
(210,'The council invites Yi','Surviving pupils seeking a teacher','A memorial can endure even if the school cannot reopen.'),
(236,'Wukong and Master Yi','A pupil who learned with a staff','Village teachers see another way to pass on Wuju.'),
(238,'The second hearing','Survivors confronting a child among the invaders','The first account counted the dead. The next asks who fought.'),
(225,'Bahrl’s petitioners','Families asking for passage','The request covers civilians. Soldiers gain no right to cross.'),
(242,'Ferry crews','People who have reached Bahrl’s shore','A boat can meet them there. Others still have to reach it.')],
'Would a parent put a child on the shelter register if a commander could read it tomorrow?')
page('Houhjo   /   What can the islands promise?','Council negotiations give way to testimony. The same alarm sounds different to a custodian and a ferryman.',[
(255,'Sudaro’s crews','Workers asked to promise a timetable','They want the piers repaired before they commit.'),
(256,'Galrin’s delegates','The island supplying the stores','Galrin wants to know where each consignment goes.'),
(246,'Supporters in Galrin','People who remember help arriving late','Shared officers appeal to those fearing another landing.'),
(269,'Pallas survivors','Witnesses living far from the temple','Galrin can preserve testimony without controlling the site.'),
(280,'The council','A family deciding how much to disclose','A private account can stay outside the temple record.'),
(289,'Displaced hunters','Trackers reading signs on unfamiliar ground','Their knowledge travels with them. Their authority has limits.'),
(290,'Galrin custodians','Households facing an unexplained alarm','Who should answer when the trackers find no trail?'),
(291,'Ferrymen and trackers','Crews preparing an evacuation','Their first concern is a marked path and boats ready to leave.')],
'If the alarm sounds again, whose judgment should a family trust enough to leave home?')
page('Shon-Xan   /   Who gave permission?','The moot records agreements. A teacher, a porter and a family can each challenge what a signature permits.',[
(297,'Village speakers','People asked to provide the levy','They offer mutual defense while keeping local authority.'),
(298,'Veterans','Captains who want plans in place','They want common orders before the next emergency.'),
(305,'Teachers','Schools protecting their independence','They can share drills without taking on apprentices.'),
(315,'The moot asks Darha','Families whose names appear on the roll','They decide whether the list leaves Shon-Xan.'),
(321,'Refuge keepers','Guides with duties outside the moot','The Kinkou must agree to help on the trails.'),
(325,'Captains and the moot','Escorts who must cover a refusal','If the Order declines, village guides still need a plan.'),
(344,'A porter from Puboe','Families exposed by a copied list','A witness forces the moot to ask who could read the book.'),
(348,'Lhotlan households','Uphill growers and the lower market','One feels a failing current. The other depends on the ward.')],
'Who should bear the first risk of changing the ward, the uphill growers or the families below?')
page('Zhyun   /   Who can be believed?','The council writes like an investigator. The appeals bring the people behind its evidence back into the room.',[
(367,'The council','Carriers, storekeepers and former wardens','Witnesses choose their terms. Silence proves nothing.'),
(402,'Kashuri workshops','Suppliers seeking control of purchasing','Other districts can object to the power given to the city.'),
(403,'A private sponsor','Clerks balancing two sets of accounts','The sponsor funds the inquiry. The council keeps the docket.'),
(384,'The local office','An investigator with separate duties','Kinkou participation depends on a willing investigator.'),
(389,'Young recruits','People deciding whether training helps them','They can ask the council to pursue a public agreement.'),
(406,'Witnesses at Tuula','Residents asking for an answer','Kennen can listen in person. The appeal survives his absence.'),
(408,'Village clerks','Witnesses who fear being identified','A clerk can take a challenge without exposing a name.'),
(409,'Civil clerks and wardens','Two officials accountable for custody','Both must sign an emergency custody order.')],
'If a witness needs secrecy and a prisoner needs to challenge the evidence, who gets to see the file?')
page('Noxian Ionia   /   Who is “we”?','The opening voice belongs to the occupation administration. Its idea of the public changes with the government.',[
(414,'Colonial administrators','Officials inheriting a disordered occupation','Three payrolls and empty berths leave them asking who pays.'),
(421,'The commissariat','Imperial officials allocating supplies','Noxus has first claim on what the colony produces.'),
(424,'The commissariat','Planners offering the garrison to Noxus','The empire decides whether to renew the campaign.'),
(425,'Garrison officers','Commanders who equate pay with authority','Civilian officials keep their desks but lose control of orders.'),
(428,'A Black Rose intermediary','An indebted administration weighing an offer','Refinancing gives a patron influence over appointments.'),
(431,'Settlement delegates','Soldiers and residents sharing one chamber','Households can challenge the garrison’s claim to their stores.'),
(433,'The settlement council','People facing a transfer of authority','Wages and disputed homes matter alongside the border.'),
(436,'The local administration','A treasury ready to pay its own way','The colony can balance its books. Noxus still has a say.')],
'How would the occupation read if the opening account belonged to a family disputing ownership of its home?')
head('Across the border   /   One question, two accounts','Read across each pair. The excerpts come from the focus descriptions. The questions connect separate branches.')
for j,(q,l,n,r,m) in enumerate([
('Who gets to speak for displaced families?','Navori',139,'Bahrl',194),
('Who can open the crossing?','Bahrl',225,'Navori',151),
('Whose memory of the war shapes the next decision?','Navori',60,'Houhjo',269),
('What can a list of names prove?','Shon-Xan',344,'Zhyun',367),
('What does a change of government leave behind?','Noxian Ionia',414,'Navori',97)]):
 y=451-84*j
 write(33,y,q,772,14,1)
 for x,k,i in [(33,l,n),(432,r,m)]:
  write(x,y-20,k+'   /   '+A[i]['t'],375,11,1)
  phrase=A[i]['d'].split('. ')[0].rstrip('.')+'.'
  words=phrase.split();lines=['']
  for word in words:
   if fm.stringWidth(lines[-1]+' '+word,'R',11.5)>357:lines.append('')
   lines[-1]=(lines[-1]+' '+word).strip()
  assert len(lines)<=2,(i,lines)
  for z,s in enumerate(lines):write(x,y-38-z*14,('“' if z==0 else '')+s+('”' if z==len(lines)-1 else ''),370,11.5)
 g.setLineWidth(.5);g.line(33,y-66,809,y-66)
write(33,27,'Azir   /   English national focus descriptions     •     The country sheets interpret the writing. Their closing questions are prompts for discussion.',777,10)
g.save()
doc=mu.open(path)
assert len(doc)==7
for p in doc:
 assert not p.get_images()
 assert all(12<x[0] and x[2]<W-12 and 12<x[1] and x[3]<H-12 for x in p.get_text('words'))

