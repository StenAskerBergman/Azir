from pathlib import Path
src=Path('documentation/Freljord 990/Charts/power.py').read_text('utf8').split("chart('AVA'")[0]
exec(src[:src.index(" text(W/2,26,")].replace('Freljord - Who holds power.pdf','Demacia, Noxus and Targon - Who holds power.pdf').replace('Freljord •','Demacia, Noxus and Targon •').replace(' /  18',' /  32')+""" text(W/2,26,'AZIR    /    990     •     '+labelnote,780,9.5)
 g.showPage()
""")
labelnote='Political routes    /    The outcome depends on campaign decisions'
chart('DEM','Demacia','Can the crown protect its people while the Mageseekers decide who counts as a threat?',
'Jarvan III holds the throne','Sylas has supporters inside Demacia. Lord Eldred can turn the crown’s dependence on his Order into political power.',[
('The royal house|Keep the crown at the centre|of the response.','The succession|After the old king is gone,|Jarvan IV can take the reins.','Take Back Control|The crown can challenge the|Order’s treatment of mages.'),
('The Mageseekers|Entrust the crisis to the Order|that already hunts mages.','Promote the Order|Its organization offers a way|to fight the rebellion.','Eldred’s ascendancy|Eldred can move from influence|behind the court to leadership.'),
('Accommodation|Treat persecution as a cause|of the conflict.','Mending the Rift|Avoid civil war and build a|settlement with mages.','If fighting has begun|Negotiations offer a separate|route to a reunited country.')],
'What if the crown wins without settling the future of the Order?',
'The Mageseekers can remain a political obstacle after peace. A settlement with Sylas and control of the Order are distinct problems.|Abroad, the crown can prioritize an anti-mage alliance or seek partners for strategic defense.','COMPETING RESPONSES')
chart('MRE','Mage Rebellion','Can Sylas secure freedom through a settlement with the crown?',
'Sylas leads the rebel cause if it takes the field','Demacia owns the disputed lands in 990. Rebel cores include Uwendale, Fossbarrow and the Petricite Grove.',[
('Negotiations|Test whether the crown will|accept mages in public life.','A common settlement|Seek peace while there are still|people on both sides to save.','We Stand United|Reunion depends on the terms|reached with Demacia.'),
('Total victory|Reject an agreement that leaves|the crown able to persecute.','Fight to the end|Keep the rebellion in the field|until it can dictate terms.','After victory|The victorious movement faces|its own choices on expansion.')],
'What if the rebels inherit the crown’s ambitions?',
'Both sides have routes against the central states and the coast. A change of government can leave the same neighbours at risk.|The movement starts without its own territory. Its country tree belongs to the uprising.','RIVAL WAR AIMS')
chart('NOX','Noxus','How does Swain hold an empire together when each pillar of the Trifarix has its own following?',
'Jericho Swain leads the Trifarix','The Grand General shares the work of rule with Darius and the Faceless. These three priorities can coexist.',[
('Might   /   Darius|The Hand looks to soldiers|and the reckoning arenas.','The Trifarian Legion|Build authority through service|and battlefield command.','The military question|Can the centre direct warbands|whose loyalty runs to their chiefs?'),
('Vision   /   Swain|Bring provincial accounts and|reports before the government.','Stewards and strategists|Use appointments and service|to bind the provinces.','The provincial question|What does the empire owe those|who supply its armies?'),
('Guile   /   The Faceless|Cultivate information through|houses and foreign courts.','The Black Rose question|LeBlanc has her own network|within the empire.','A separate choice|Purge the cabal or bargain|for what it can provide.')],
'What if Swain bargains with LeBlanc?',
'The bargain and the purge exclude one another. A compact gives the cabal leverage without awarding it the Faceless seat.|Bel’zhun joins the Noxian Federation at startup. Other dependencies draw their authority from separate arrangements.','THREE PILLARS OF RULE')
chart('TAR','Targon','Who can call the mountain to arms when the temples and villages disagree?',
'Leona leads the Solari government','Lunari families contest persecution. The Rakkor villages include people of both faiths and supply the levy.',[
('Solari authority|Strengthen the temples and|their control of the levy.','Leona or Rahvun|Leona can own the settlement.|Rahvun organizes the Purists.','A harder line|Rahvun can lead the Solari side|if the Eclipse conflict breaks out.'),
('Lunari recognition|Give hidden congregations|a public voice.','Diana’s supporters|Aphelios and Alune can act in|secret or risk a visible strike.','A rival leadership|Diana can lead the Lunari side|of the Eclipse conflict.'),
('Rakkor authority|Atreus demands a voice for|those who provide the soldiers.','Village levies|Local assemblies control stores,|training and rotations.','The temple question|Seek a limited handover or|issue an ultimatum.')],
'What if the villages refuse to choose a faith?',
'Taric and Soraka offer protection and mediation. Reconciliation can give all three constituencies a role in rebuilding.|Atreus can challenge temple authority without claiming a celestial right to rule.','COMPETING MANDATES')
def local(tag,name,lead,context,q,paths,turn,answer,cap='SOURCES OF POWER'):
 global labelnote
 labelnote='Opening government and regional pressures    /    The closing dilemma is hypothetical'
 chart(tag,name,q,lead,context,[tuple(a.split('~')) for a in paths],'What if '+turn+'?',answer,cap)
def border(t,name,ruler,seat,other,neighbour,risk,question,outcome):
 guarantee=t in 'ARB RIJ KLS BLH SKA PLY NOC'.split()
 coast=t in ('PLY','STO','CQI')
 units=len(re.findall(r'(?m)^\s*division\s*=',Path('history/units/'+t+'.txt').read_text('utf-8-sig')))
 land={'ARB':4,'RIJ':5,'PLY':3,'KLS':6,'BLH':4,'SKA':6,'TOK':7,'VAR':5,'TGC':5,'STO':1,'NOC':6,'CQI':0}[t]
 line2=str(land)+' land neighbours' if land>1 else ('One land neighbour' if land else 'No land neighbours')
 local(t,name,ruler+'   /   '+seat,other,'What can '+name+' ask of a neighbour powerful enough to threaten it?',[
 'Local defense|'+str(units)+' divisions at the opening~'+line2+'|'+('Watch the approaches to|the outer islands.' if not land else 'The government must decide|which approaches to cover.')+'~The local stake|'+risk,
 'Regional pressure|'+neighbour+'~'+('A possible guarantee|Demacia can pledge to|defend the country.' if guarantee else 'Independent at the start|No outside government begins|as the country’s overlord.')+'~'+('A limit on protection|A guarantee leaves the local|government in office.' if guarantee else 'A diplomatic choice|A pact could bring troops closer|to the government’s seat.'),
 ('The coastal campaign|Palclyff and Stonewall share|a place in western war plans.' if coast else 'The central campaign|The border states can become|targets of a united Demacia.')+'~Two possible aggressors|The crown and the victorious|rebels have parallel campaigns.~A threat to sovereignty|The campaign can seek annexation|or impose subject rule.'
 ],question,outcome)
border('ARB','Arbormark','Magistrater Arjen','Arbormark','Arjen also holds the Arborian Steppe between Demacia, Rijenland, Skaggorn and the Frost-Oath Clan.','Demacia can seek an|anti-mage alliance.','The steppe faces the northern|clans as well as the crown.','the crown wants help hunting mages','Would Arjen accept protection if the price were enforcing Demacian policy on the steppe?')
border('RIJ','Rijenland','Juren the Bold','Rijenland','Juren holds the Rijen Gates and the Open Wastes. Demacia can single out his country in its modernization campaign.','The crown can seek a proving|ground for its modernized army.','The gates and the wastes call|for different defenses.','the guarantor sends the army Juren fears','Would Juren trust a new promise from Demacia, or seek a second line of support through Arbormark and Nockmirch?')
border('PLY','Palclyff','Piarre Yaeshiff','Palclyff','The government holds Argentine Pass between Demacia, Kalstead and Noxus. Both great powers share a land border with it.','Demacia sees a possible|strategic partner at the pass.','Control of Argentine Pass|gives the court leverage.','both empires request passage','Which army could Piarre afford to turn back? A defensive pledge from Demacia does not settle transit rights.')
border('KLS','Kalstead','Reckoner Sartu','Kalsted','The realm holds the Silent Forest. Its borders touch both Demacia and Noxus as well as four smaller governments.','Palclyff and Rijenland offer|routes toward Demacia.','The forest offers a second|position beyond the capital.','an allied column enters the Silent Forest','Would Sartu accept a foreign guard if that made the forest a target for the other great power?')
border('NOC','Nockmirch','Lord Kriel','Nockmirch','Kriel governs the quarries and Traitor’s Run. Smaller states separate his realm from both Demacia and Noxus.','Rijenland and Kalstead stand|between Kriel and the crown.','The quarries are valuable even|to armies passing through.','the crown promises soldiers it cannot send directly','Who would let reinforcements through? Kriel needs neighbours willing to open a route before a distant promise can help.')
border('BLH','Boleham','Benjamin Falur','Boleham','Falur governs Argent Valley on the Noxian frontier. Kalstead and Nockmirch stand between him and the Demacian court.','Noxus can reach Boleham|across a common border.','Argent Valley and the capital|must share the defense.','Demacia offers protection from across the border states','Would Falur risk provoking his immediate neighbour before any help could arrive through Kalstead?')
border('SKA','Skaggorn','Bjerg Hornbridge','Skaggorn','A tribal government holds Skaggornian Pass and the Frostbitten Hills beside the Frost-Oath Clan.','Vrynna answers to Sejuani.|Skaggorn governs itself.','A pass open to allies could|also expose the hills.','the Frost-Oath warriors request a route south','Can Bjerg offer passage to Vrynna without taking sides between Sejuani and the Demacian crown?')
border('TOK','Tokogol','Sven Eurthen','Tokogol','The chiefdom reaches from the mouth of the Dalamor to the Ironspike Plains and borders both Noxus and the Notai.','The Delverhold and Warmasons|both answer to Noxus.','The river mouth and the plains|connect different neighbours.','Noxus asks for an escort across the plains','Would Sven commit warriors to the empire if that left the routes to the northern camps exposed?')
border('VAR','Varju','Village Elder Tor','Varju','The chiefdom holds the Western Slopes and the Plains of Desolation. Its neighbours include Noxus and the Warmasons.','Noxian power can reach Tor|through two governments.','An army on the plains can|leave the slopes exposed.','the Warmasons ask to survey the slopes','Does Tor treat the surveyors as neighbours or as agents of the imperial government that commands them?')
border('TGC','The Gray Claw','Tribesman Varj','The Gray Claw','The hunting grounds and Forgotten Plain lie between Skaggorn, Nockmirch, Tokogol, Varju and the Warmasons.','The Warmasons bring imperial|interests to the frontier.','The hunting grounds lie under|the tribe’s own authority.','a neighbour wants to fortify the hunting grounds','Would Varj trade access to the grounds for protection from a western campaign that might never arrive?')
border('STO','Stonewall','Aj Ni Noorin','Stonewall','The oligarchy holds Rokrund Bay and the Southern Varju Cliffs. Noxus is its only land neighbour.','Noxus surrounds Stonewall|on the landward side.','The bay gives the government|an alternative to land routes.','the land border closes','Would Noorin seek a naval protector if that protector might later demand control of Rokrund Bay?')
border('CQI','Conquerer Isles','Explorer Jack Stormer','Forgotten Point','The island government also holds the Western Conquerer Isles and the Outer Archipelago. It has no land frontier.','A distant fleet can reach the|islands without a land border.','A fleet defending the outer isles|cannot guard every anchorage.','the first foreign ships offer protection','Could Stormer accept escorts without letting an outside power determine who may use the anchorages?')
local('DEL','The Delverhold','Alyssa Roshka Gloriana val-Lokan governs under Noxus','The Ironspike Mountains, Lower Delverhold and Northern Quarries belong to an imperial subject.','Who has first claim on the iron when the north and the imperial capital both need it?',[
'Alyssa’s government|Local officials administer|the mountain holdings.~Northern Quarries|The workforce and the roads|are local responsibilities.~The home front|An urgent imperial shipment|could delay local repairs.',
'Swain’s government|Noxus stands above|the Delverhold.~The Ironspike Tithes|Imperial foundries look north|for their supply of iron.~The cost of empire|The same routes must carry|the materials to the legions.',
'The northern frontier|Notai and Red Snow both|border the Delverhold.~Western pressure|A united Demacia can pursue|the Delverhold in its Noxian war.~The price of defeat|A successful demand could|replace one overlord with another.'
],'the quarries cannot meet the next tithe','Does Alyssa send the iron south and leave the mountain roads exposed, or hold it back and answer to Swain?')
local('WAR','Warmasons','Tamara Colette governs a Noxian subject','The Warmasons hold their quarries, the Conquered Villas and the Howling Plains.','Who controls the roads when the people who survey them answer to Noxus?',[
'Tamara Colette|The local administration|holds three states.~Warmason’s Quarries|The capital gives Colette a base|for supplying construction.~Local obligations|Keeping roads open takes hands|the empire also needs.',
'The imperial command|Noxus is the overlord.~Surveys and roads|The imperial programme uses|Warmasons to plan expansion.~Military leverage|A road to a neighbour can also|serve an advancing legion.',
'Border governments|Varju, Tokogol and the Gray Claw|share borders with the subject.~A western threat|Demacia and its rebel alternative|can target the Warmasons.~A rival overlord|Their Noxian campaign can seek|to impose subject rule.'
],'a village refuses a survey','Would Tamara disclose the purpose of the road to gain cooperation, or follow imperial orders and risk resistance?')
local('HLD','Holdrum','Brannin of Sea heads the oligarchy','Holdrum controls Lower and Upper Holdrum, Mount Pilt and the Northern Tributary.','Can a government between Piltover and Noxus decide who uses the river?',[
'Brannin of Sea|Lower Holdrum is the seat|of local power.~The tributary|The river and uplands belong|to the same government.~The local stake|A safe channel matters to those|whose livelihoods depend on it.',
'Piltover|The Council governs the|neighbouring city.~Mount Pilt|The mountain belongs to Holdrum|despite its familiar name.~Commercial pressure|Piltover can seek favourable terms|without owning the mountain.',
'Noxus|The empire shares the other|land frontier.~Alternative routes|Swain’s government has reason|to find routes around Piltover.~A bargaining position|Neither neighbour starts as|Holdrum’s overlord.'
],'Noxus offers to pay for a route around Piltover','Would Brannin accept the investment if it put imperial traffic ahead of local boats on the Northern Tributary?')
local('BLZ','Bel’zhun and Northern Shurima','Dorrik heads the Noxian administration at Bel’zhun','Five states fall under the northern administration. Its subject relationship and federation membership are separate ties.','Whose government speaks for the occupied coast?',[
'Bel’zhun|Dorrik governs from the port.~The imperial settlement|Noxus establishes colonial or|puppet status at the opening.~The Federation|Noxus also brings Bel’zhun|into its faction.',
'Tereshni|The Desert’s Keep retains|a Tereshni core.~Steward Ta’Fik|His country history names him|for a separate administration.~No opening territory|The Keep begins under Bel’zhun.|Ta’Fik has no state of his own.',
'Urzeris|The Sai’s Hold retains|an Urzeris core.~Zikka Taum’Vin|His country history identifies|a separate local leadership.~No opening territory|Bel’zhun holds the state at the|beginning of the campaign.'
],'the empire loses its grip on the interior','Would the port still speak for both inland communities? A surviving territorial core alone puts neither leadership in office.')
labelnote='Noxian Ionia    /    Colonial politics and the terms of a handover'
chart('NIO','Noxian Ionia','Who gets the last word when an occupation becomes a permanent settlement?',
'The Colonial Administration answers to Noxus','The garrison holds Bahrli Outpost, Fae’lor and the Southern Boundary. Four governments can direct its future.',[
('Imperial Charter|Keep the commissariat|in charge.','Imperial supplies|Hold the posts or seek|a renewed campaign.','Imperial approval|Noxus decides whether|to authorize war.'),
('Military Directorate|Give the officers control|of stores and orders.','Separate payroll|Fund a shore reserve|and garrison courts.','Military rule|Civilian offices lose|their power to intervene.'),
('Black Rose patrons|Refinance debts through|a private intermediary.','Sealed appointments|A patron influences|the civil offices.','Local oversight|The treasury can require|a countersignature.'),
('Settlement Council|Give households a voice|beside the soldiers.','Protect the stores|Delegates can resist|requisitions.','Talks with Ionia|Seek reunification or|joint coastal defense.')],
'What if Noxus refuses independence?','A locally funded administration can pursue separation after a refusal or an expired request, subject to eligibility.|A defensive compact can coexist with independence. A negotiated handover rules out both.')
def borrow(folder,tag):
 import ast
 global labelnote
 src=Path('documentation/'+folder+'/power.py').read_text('utf8')
 for x in ast.parse(src).body:
  if isinstance(x,ast.Expr) and isinstance(x.value,ast.Call) and getattr(x.value.func,'id','') in ('page','chart','minor') and ast.literal_eval(x.value.args[0])==tag:
   args=[ast.literal_eval(a) for a in x.value.args]
   labelnote=args.pop() if len(args)==10 else 'Regional campaign    /    Political routes and their limits'
   if x.value.func.id=='minor':args[6]='What if '+args[6]+'?';args.append('WHO HAS AUTHORITY?');labelnote='Opening relationships and a hypothetical dilemma'
   chart(*args);return
 raise ValueError(tag)
for k in ['FOC','STP','AVA']:borrow('Freljord 990/Charts',k)
for k in ['PLT','AUR','CRY','NAZ','XER']:borrow('Southern power charts',k)
def sai(t,name,leader,home,focus,terrain,choice,q,scenario):
 global labelnote
 labelnote='Great Sai    /    Local campaigns and shared camp decisions    •    Hypothetical closing dilemma'
 chart(t,name,q,leader+' governs from '+home,terrain,[
 ('The captains|Settle disputes over routes|and shares of the spoils.','The spoils ledger|Record obligations so a powerful|captain can be challenged.','Local authority|'+choice),
 ('The route keepers|Mark roads and provide|waystations for the bands.','Guard the wells|Secure the water on which|every returning party depends.','The cost of a raid|A band that leaves the wells|needs someone to hold them.'),
 tuple(focus.split('~'))],scenario[0],scenario[1],'SOURCES OF POWER')
sai('GWS','Great Western Sai','Nafir','the Great Western Sai','The western scouts|Learn the passes into|the upper range.~Upper Range Watch|Report on movement through|the high ground.~A boundary of power|Targon’s temples have no rule|over these western camps.','The Upper Targonian Range belongs to the western bands. Crystal Scar and Xerath’s Order lie between them and Targon.','A settlement among western|bands binds their own camps.','Who speaks for the passes when the desert and the mountain need the same road?',('What if the Scar asks for a guarded caravan route?','Would Nafir commit fighters to a merchant convoy if the same scouts were needed to watch the approaches to the wells?'))
sai('GES','Great Eastern Sai','Safir','the Great Eastern Sai','M’wati lookouts|Mark approaches between|the camps and the cliffs.~Reports to the captains|Observers bring knowledge of|the routes back to camp.~No common sovereign|Nafir still governs the western|bands across the frontier.','Safir holds the Greater Sai Dunes and M’wati Cliffs beside the approaches to Bel’zhun and Nashramae.','The eastern assembly settles|disputes among its own bands.','Can the eastern captains defend the wells while watching the occupied coast?',('What if Bel’zhun wants the cliff reports?','Would Safir share information for safe passage if the same reports could expose the camps to Noxian patrols?'))
sai('JKL','Jakkel','Ira','Jungles Approach','Frontier guides|Teach fighters where desert|roads give way to jungle.~Boundary Watch|Bring observations from|the approach back to camp.~The reach of the guides|Knowing the path grants no|authority inside Ixtal.','Ira’s government of mages holds one state beside the Great Eastern Sai, Shakkal and Ixtal.','The camp accord settles local|duties at the frontier.','Who decides what a guide may reveal about the jungle frontier?',('What if a stronger band demands a guide?','Would Ira trade a reliable path for a promise of protection, knowing that the same route leads back into the camp?'))
g.save()
doc=mu.open(path)
print(len(doc),len(doc.get_toc()),tags)
assert len(doc)==len(set(tags))==32
for p in doc:
 assert not p.get_images() and abs(p.rect.width-W)<.01 and abs(p.rect.height-H)<.01
 for b in p.get_text('dict')['blocks']:
  for l in b['lines']:
   for s in l['spans']:
    assert s['color']==0
    if s['size']<9.3:print('fix',s['text'])



