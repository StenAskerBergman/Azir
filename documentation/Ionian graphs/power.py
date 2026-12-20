from pathlib import Path
srcwall=Path(__file__).with_name('wall.py').read_text('utf8')
exec(srcwall.split("start('Navori'")[0].replace('Ionia - Wall charts.pdf','Ionia - Who holds power.pdf').replace('Six stories in 990','Who holds power in 990?'))
def chart(c,q,gov,conflict,paths,turn,consequence):
 start(c,q)
 # The opening government, rival programmes and their consequences.
 node(W/2,465,595,'990    /    '+gov+'|'+conflict)
 global prev
 prev=[(W/2,465)]
 row(366,[r[0] for r in paths],[0]*len(paths),True)
 row(282,[r[1] for r in paths],range(len(paths)))
 row(198,[r[2] for r in paths],range(len(paths)))
 g.setLineWidth(.9);g.line(35,145,807,145)
 text(W/2,114,turn,760,16,1)
 for j,s in enumerate(consequence.split('|')):text(W/2,86-19*j,s,760,12.5)
 g.showPage()
chart('Navori','Can the Placidium defend Ionia without taking power away from the provinces?',
'Irelia leads Navori','Irelia holds office at the Placidium. Bahrl, Houhjo, Shon-Xan and Zhyun each govern themselves.',[
('Karma’s Charter|Villages want the right|to refuse central orders.','Council takes office|The council prepares a|compact with local vetoes.','Karma leads on ratification|The provinces keep a say|over what they contribute.'),
('Irelia’s Call|The provinces need allies|against another invasion.','Joint Assembly|Seek four provincial replies|and organize local watches.','Irelia stays in office|The assembly can call its|ministers to account.'),
('Brotherhood Rule|Veterans want one army|under a single command.','Council takes office|Centralize recruitment,|weapons and supply.','Shaito takes the mandate|A standing army makes|forced unity possible.'),
('Shadow Accord|Zed offers the Order’s|agents and secret routes.','Council takes office|The Placidium Council|replaces Irelia.','Zed can take office|Appoint him separately once|service terms are met.')],
'What if the council recalls Zed?',
'The Placidium Council resumes power. The Order’s military role and the right to govern are separate questions.|Xayah can secure a hearing for the hills, but the 990 delegation route gives her no claim to the chair.')
chart('Bahrl','Who gets to use the names of the families who fled the fighting?',
'Bahrl Provincial Council','Bahrl holds Epool and Wuju. The Colonial Administration holds Bahrli Outpost across the frontier.',[
('Village elders|Families gave their names|to civilian stewards.','Protect the register|Keep the records sealed|and publish the accounts.','Elders of Bahrl|The council answers to|elders who guard the names.'),
('Wuju teachers|Can the school survive|the loss of its students?','Restore the school|Find a teacher and let|students choose service.','Wuju Restoration|The school shares its skills.|The council still governs.'),
('Epool veterans|Survivors fear another|attack through the outpost.','Watch the crossing|Hear witnesses and organize|village companies.','Epool Resistance|Villages guard the frontier.|Bahrli can remain foreign.'),
('Provincial delegates|Can outside allies help|keep the shelters open?','Negotiate guarantees|Seek a partner for the|joint defense agreement.','Join the Covenant|Delegates commit Bahrl|to a shared defense.')],
'What if the register is breached?',
'The elders lose their route to a settlement. The council can still turn to the school, the village companies or its allies.|Master Yi and Wukong are in Bahrl. Restoring Wuju gives neither of them the government.')
chart('Houhjo','Who speaks for two islands when trade, defense and memory pull them apart?',
'Local Councils of Houhjo','Galrin and Sudaro govern together. Navori holds Nistaram, where the councils seek access for a Pallas visit.',[
('Island delegates|Each council wants a say|in what the other spends.','Two signatures|Audit the ferries and publish|the joint accounts.','Island Accord|Both councils share authority|under the published terms.'),
('Harbour merchants|The ports need open routes|and work for their yards.','Negotiate access|Agree terms with each port|and build storm reserves.','Maritime League|The councils back shipyards|while a home port operates.'),
('Pallas survivors|Families want protection|for their homes and names.','A shared oath|Hear survivors and train|guardians for the coast.','Guardians of Pallas|The watch answers to island|households under the oath.'),
('Covenant delegates|The crews could defend|more than their own shores.','Take the accord abroad|Seek terms with a willing|provincial partner.','Greater Ionian Covenant|Island crews train alongside|the other provinces.')],
'What if Houhjo controls Nistaram itself?',
'The councils can authorize the Pallas visit at home. While another country holds the site, access depends on its response.|The host can control entry to the site without governing either island.')
chart('Shon-Xan','Can outsiders protect the mountain roads without deciding who may travel them?',
'Shon-Xan Provincial Moot','The villages authorize the moot. Captains seek standing powers, while the families want control of the shelter roll.',[
('Village delegates|Who should issue|orders and writs?','Open the books|Bring villages, schools|and tribes to the moot.','Mountain Moot|Local delegates keep|the public purse.'),
('Darha’s supporters|Ask Karma to witness|the shelter roll.','Seek her consent|Families decide if the|roll leaves Shon-Xan.','Sacred Mandate|Darha speaks for the|policy as an adviser.'),
('Refuge keepers|Rescue crews need|safe mountain routes.','Work with the Kinkou|Agree which trails the|guardians can open.','Guardians of Balance|Guides respect the|limits of the refuge.'),
('Patrol captains|The Order can help|guard the passes.','Set public limits|Separate duties and|ban secret warrants.','Shadow Accord|The moot defines the|Order’s patrol powers.'),
('Vlonqo delegates|Growers want control|over harvest terms.','Consent at market|Agree the terms of|the flower trade.','Treaty of Vlonqo|Harvest rules shape|the public accounts.')],
'What if Darha declines?',
'The Sacred Mandate closes. The moot can govern on its own or seek help from the Kinkou, the Order or Vlonqo.|Even if Darha accepts, she advises the moot. She never takes its seat.')
chart('Zhyun','Can the council investigate the people who pay for its security?',
'Council of Zhyun','An inquiry into the wardens follows signatures, payments and young recruits. Kennen can hear appeals.',[
('Civil witnesses|The public wants an|account of the case.','Independent court|Protect testimony and|review the orders.','Restored Council|Publish what the|evidence supports.'),
('Kashuri armories|The city wants a say|in arms contracts.','Expand the yards|Audit suppliers and|place arms orders.','Kashuri Directorate|The armories direct|procurement.'),
('Private sponsor|Who is prepared to|pay for the inquiry?','Follow the money|Confirm the claim and|secure acceptance.','Shadow Council|A hidden payment|erodes public trust.'),
('Kinkou investigators|Witnesses need|protection to speak.','Witness Compact|Separate the inquiry|from Kinkou duties.','Kinkou Settlement|The council hears|protected evidence.'),
('Yánléi recruits|Young people want|access to training.','Seek a public pact|Get agreement for|the training scheme.','Yánléi Revolution|The council retains|appointment rights.')],
'What if the Order never answers?',
'Without acceptance, the private sponsorship and public training routes cannot proceed. The local council stays in office.|A paid contract proves who funded that job. It does not establish who commands the province.')
chart('Noxian Ionia','Who gets the last word over the garrison, the stores and the future of the occupation?',
'Colonial Administration under Noxus','The colony holds Bahrli Outpost, Fae’lor and the Southern Boundary. Noxus is its imperial overlord.',[
('Imperial Charter|The commissariat wants|the empire supplied first.','Imperial priority|Hold the posts or ask|Noxus for a new campaign.','Remain imperial|A campaign request still|needs authorization.'),
('Military Directorate|Officers want control of|appointments and supplies.','Separate payroll|Reserve troops and military|courts strengthen the officers.','Officer control|Civilian offices lose their|power to intervene.'),
('Black Rose patrons|Private sponsors offer|access to supplies.','Closed ledger|Patrons influence who signs|the administration’s orders.','Power behind the offices|Civil titles survive while|patrons shape spending.'),
('Settlement Council|Residents want a veto over|military requisitions.','Protect households|Delegates can stop soldiers|taking municipal stores.','Negotiate with Ionia|Seek a handover or agree|to joint coastal defense.')],
'What if Noxus refuses to let the colony go?',
'Officers, patrons or settlers can fund local government and petition for release. After refusal or silence, the colony can declare independence.|A compact can coexist with independence. Negotiated reunification rules out both and requires a separate handover.')
g.save()
doc=mu.open(path)
assert len(doc)==6
for p in doc:
 assert not p.get_images()
 assert all(12<x[0] and x[2]<W-12 and 12<x[1] and x[3]<H-12 for x in p.get_text('words'))

