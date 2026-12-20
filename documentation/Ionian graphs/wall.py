from pathlib import Path
src=Path(__file__).with_name('build.py').read_text('utf8')
exec(src.split('pdf=out')[0])
import pymupdf as mu
path=out/'Ionia - Wall charts.pdf'
g=Canvas(str(path),pagesize=(W,H))
g.setTitle('Ionia | Six stories in 990')
def text(x,y,s,w,size=12,b=False):
 f='B' if b else 'R'
 size=min(size,w/fm.stringWidth(s,f,1))
 if size<9.5:print('small',s,size)
 g.setFont(f,size);g.drawCentredString(x,y,s)
def node(x,y,w,s,heavy=False):
 lines=s.split('|')
 g.setFillGray(1);g.setLineWidth(1.7 if heavy else .85)
 g.rect(x-w/2,y-24,w,48,fill=1);g.setFillGray(0)
 for j,line in enumerate(lines):
  text(x,y+(len(lines)-1)*6.7-j*13.4-4,line,w-12,13 if not j else 11.6,not j)
def line(a,b):
 x,y=a;u,v=b
 g.setLineWidth(1)
 h=(y+v)/2
 g.line(x,y-24,x,h);g.line(x,h,u,h);g.line(u,h,u,v+24)
 g.line(u-3,v+29,u,v+24);g.line(u+3,v+29,u,v+24)
def start(country,question):
 global prev
 prev=[]
 g.bookmarkPage(country);g.addOutlineEntry(country,country)
 text(W/2,545,country,780,27,True)
 text(W/2,519,question,780,15)
def row(y,items,parents=None,choice=False,width=786):
 global prev
 count=len(items);step=width/count
 pos=[(W/2+(i-(count-1)/2)*step,y) for i in range(count)]
 if parents is not None:
  for i,pp in enumerate(parents):
   for j in ([pp] if isinstance(pp,int) else pp):line(prev[j],pos[i])
 if choice:
  label='CHOOSE ONE'
  g.setFillGray(1);g.rect(W/2-48,y+29,96,14,stroke=0,fill=1);g.setFillGray(0)
  text(W/2,y+32,label,90,10.5,1)
 for i,s in enumerate(items):
  if s:node(*pos[i],min(step-10,440),s,choice)
 prev=pos
def end():
 g.setLineWidth(.7);g.line(33,91,809,91)
 text(W/2,72,'THE IONIAN CONGRESS    /    CHOOSE ONE',775,10.5,1)
 row(40,['Our Own Seal|Keep provincial authority.','A League of Provinces|Open talks on federation or union.'],width=685)
 g.showPage()
start('Navori','Who should speak for Ionia after the invasion?')
row(469,['Placidium Assembly|Rebuild the capital and hear the provinces.'])
row(384,['Karma’s Charter|Let villages refuse|central demands.','Irelia’s Call|Ask four provinces|to defend one another.','Brotherhood Rule|Put the army under|one national command.','Shadow Accord|Bring Zed’s Order|into government.'],[0]*4,True)
row(308,['Sanctuary roads|Rebuild homes and give|refuge to displaced families.','Provincial replies|Negotiate over rebuilding,|ferries, votes and guilds.','National levy|Recruit soldiers and build|state armories and depots.','Shadow schools|Train agents to sabotage|enemy supply lines.'],range(4))
row(232,['Free provinces|Protect local vetoes through|a provincial compact.','United defense|Link village watches and|seat a joint assembly.','Forced reunification|Use a standing army to|bring the provinces together.','Hidden army|Move fighters along|secret escape routes.'],range(4))
row(135,['The groves|Negotiate with the tribes over water,|wild magic and a seat at the assembly.','The Kinkou|Guard the crossings, repair the veil|and establish spirit sanctuaries.','Reconstruction  /  Choose one|Fund cooperative guilds or put|production under state control.'])
end()
start('Bahrl','Who will protect the displaced, and who will answer for Epool?')
row(469,['Seat the Bahrl Council|Open shelter halls and put stewards in charge of the register.'])
row(384,['Town watch|Keep the watch accountable to the towns.','Common command|Put the watch under a single command.'],[0,0],True,width=648)
row(305,['Hear the elders|Publish accounts and protect|the village records.','The Wuju grounds|Find a teacher and restore|the ruined school.','Witnesses of Epool|Hear survivors and bring|the crossing under review.','Terms to neighbours|Ask the other provinces|to guarantee the shelters.'])
row(230,['Review the moot|Put stores, ferries and schools|under local oversight.','Students choose|Pass on the disciplines without|forcing students into service.','The frontier|Seek passage at Bahrli and|settle the disputed crossing.','A voice at the table|Review what membership|would mean for Bahrl.'],range(4))
row(138,['The Elders of Bahrl|Keep authority with|the village elders.','Wuju Restoration|Build Bahrl’s future around|the restored school.','Epool Resistance|Back the resistance and|rebuild if Epool is held.','Join the Covenant|Bind Bahrl to the wider|provincial agreement.'],range(4),True)
end()
start('Houhjo','Can Galrin and Sudaro agree on how to defend the islands?')
row(469,['Seat the two councils|Connect the islands and bring their delegates together by ferry.'])
row(384,['Provincial defense|Train Serpentleaf healers and rebuild Sudaro.','Common command|Remember Pallas and arm the Nistaram hunters.'],[0,0],True,width=676)
row(305,['The Houhjo Accord|Combine island defense with transport across the Ghetu Sea.'],[[0,1]])
row(230,['Two signatures|Reconcile both ledgers and|publish the ferry accounts.','Open routes|Negotiate port access and|prepare for storms.','Pallas survivors|Hear testimony and train|guardians for the grove.','Island delegates|Take the accord to the|other provinces.'])
row(138,['The Island Accord|Keep the two councils|in charge together.','The Maritime League|Give the trading ports|the leading role.','Guardians of Pallas|Entrust the shores to|the guardians.','Greater Ionian Covenant|Join a wider settlement|with the provinces.'],range(4),True)
end()
start('Shon-Xan','Whose authority will the mountain communities recognize?')
row(469,['Call the Shon-Xan Moot|Link the highlands and hear the villages, schools and tribes.'])
row(384,['Village mandates|Keep defense local and fund grain reserves.','Standing mandate|Give captains permanent authority and training yards.'],[0,0],True,width=695)
row(300,['Call the seats|Register delegates|and publish spending.','A letter home|Ask Darha what her|protection would cost.','Path to Xuanain|Stock a refuge and|meet its guardians.','Approach the Shadow|Negotiate limits on|the Order’s power.','Vlonqo Market|Reopen trade and|agree flower contracts.'])
row(226,['The moot stands|Keep the passes under|public oversight.','Hands, not votes|Seek help without|offering political seats.','Neutral shelter|Protect the routes|into the sanctuary.','Separate mandates|Reject secret warrants|from the Order.','Sign by consent|Settle the terms with|the people of Vlonqo.'],range(5))
row(138,['Mountain Moot|Keep power with|the assembly.','Sacred Mandate|Accept Darha’s role|if she agrees.','Guardians of Balance|Give the guardians|charge of the refuge.','Shadow Accord|Formalize the pact|with the Order.','Treaty of Vlonqo|Govern by the terms|agreed at Vlonqo.'],range(5),True)
end()
start('Zhyun','Who can be trusted after the inquiry into the wardens and their sponsors?')
row(469,['Convene the Council of Zhyun|Reopen the berry trade and restore ties with Kotha.'])
row(384,['Provincial defense|Restore the Spirit Blossom festival and tend the groves.','Common command|Reform the Tuula wardens and expand the armories.'],[0,0],True,width=720)
row(301,['Restore the council|Hear residents and|protect the court.','Open the books|Bring Kashuri arms|makers to the table.','Audit the wardens|Find out who signed|the disputed orders.','Ask the Kinkou|Invite investigators|to share evidence.','Hear witnesses|Record the accounts|of the Yánléi.'])
row(226,['Independent court|Close the case outside|political control.','Armory orders|Equip workshops and|audit suppliers.','Follow the payment|Check the evidence|against the sponsor.','Separate jurisdiction|Define who can act|on the findings.','Young recruits|Investigate how the|movement recruited.'],range(5))
row(138,['Restored Council|Keep an accountable|civil government.','Kashuri Directorate|Give the armories|political control.','Shadow Council|Accept the Shadow|sponsor’s authority.','Kinkou Settlement|Let the inquiry shape|the settlement.','Yánléi Revolution|Give the movement|a mandate to rule.'],range(5),True)
end()
start('Noxian Ionia','Does the occupation serve Noxus, the officers, the Black Rose or the settlers?')
row(469,['Accounts of the Occupation|Review outstanding claims, repair the settlements and resupply the garrison.'],width=520)
row(378,['Imperial Charter|Keep the commissariat|in charge.','Military Directorate|Hand the government|to the officers.','Black Rose patrons|Let patrons control|appointments in secret.','Settlement Council|Give municipal delegates|a voice in government.'],[0]*4,True)
row(294,['The commissariat|Reinforce the posts and|decide whether to advance.','Separate payroll|Raise a shore reserve and|establish military courts.','Closed ledger|Conceal the accounts and|limit the patrons’ influence.','Protect households|Guarantee civilian rights|before talks with Ionia.'],range(4))
row(207,['Hold the posts|Keep a permanent garrison.','Renew the campaign|Seek another expedition.'],[0,0],True,width=400)
text(W/2,150,'OFFICERS, PATRONS OR SETTLERS CAN FUND A LOCAL ADMINISTRATION',777,10.5,1)
row(105,['Colonial independence|Ask Noxus for a separate charter|after funding local government.','Negotiated reunification|The settlement council can seek|a handover to Ionia.','Ionian compact|The settlement council can seek|joint coastal defense.'])
text(W/2,49,'Reunification rules out both independence and a compact. Independence and a compact can coexist.',775,12,1)
g.showPage()
g.save()
doc=mu.open(path)
assert len(doc)==6
for p in doc:
 assert not p.get_images()
 assert all(12<x[0] and x[2]<W-12 and 12<x[1] and x[3]<H-12 for x in p.get_text('words'))

