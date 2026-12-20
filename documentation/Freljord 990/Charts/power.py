from pathlib import Path
import re,pymupdf as mu
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
for face,font in [('R','arial'),('B','arialbd')]:fm.registerFont(TTFont(face,'C:/Windows/Fonts/'+font+'.ttf'))
W,H=landscape(A4)
path=Path(__file__).with_name('Freljord - Who holds power.pdf')
g=Canvas(str(path),pagesize=(W,H))
g.setTitle('Freljord • Who holds power in 990?')
g.setViewerPreference('PrintScaling','None')
base=Path('documentation/Ionian graphs/wall.py').read_text('utf8')
exec(base[base.index('def text'):base.index('def end()')].replace("label='CHOOSE ONE'","label=caption").replace('W/2-48,y+29,96','W/2-104,y+29,208').replace('label,90','label,201'))
tags=[]
def chart(tag,name,q,gov,context,paths,turn,answer,cap='CHOOSE ONE'):
 global prev,caption
 tags.append(tag);caption=cap
 start(name,q)
 text(55,555,tag,53,10,1);text(W-58,555,f'{len(tags):02}  /  18',60,10,1)
 node(W/2,465,645,'990    /    '+gov+'|'+context)
 prev=[(W/2,465)]
 for i,y in enumerate([366,282,198]):row(y,[p[i] for p in paths],[0]*len(paths) if not i else range(len(paths)),i==0)
 g.setLineWidth(.9);g.line(35,145,807,145)
 text(W/2,112,turn,760,16,1)
 for j,s in enumerate(answer.split('|')):text(W/2,84-20*j,s,760,12.5)
 text(W/2,26,'AZIR    /    FRELJORD     •     '+('Opening relationships and a hypothetical dilemma' if cap=='WHO HAS AUTHORITY?' else ('Core territories and their opening owners' if tag=='990' else 'National focus tree and political alternatives')),780,9.5)
 g.showPage()
chart('AVA','Avarosa','Can Ashe unite the clans while leaving their Warmothers free to disagree?',
'Ashe leads the Avarosans','Stonepicks, Mother-Garde and Red Snow are allies. Tryndamere’s clan has a closer, dependent status.',[
('The Federated Clans|Each clan keeps a voice in|the terms of union.','Common protections|Ask the clans to ratify the duties|they owe one another.','Authority from the clans|Ashe leads a federation whose|members retain a political voice.'),
('The Warmothers’ Council|Bring shared disputes before|the leaders of the clans.','Local powers|Set out what each Warmother can|still decide at her own hearth.','Authority through the council|Ashe shares decisions on matters|that cross clan boundaries.')],
'What if the gathering at Rakelstake challenges Ashe?',
'Mercy leaves room for opponents to join later. Iron Justice buys obedience at the cost of voluntary support.|A separate choice sets the response to division. Offer a compact the other side can refuse, or prepare to defend the coalition.')
chart('WIN','Winter’s Claw','How much freedom will Sejuani trade to keep the warband fed?',
'Sejuani leads the Winter’s Claw','Vrynna’s clan is her subject. The Ursine are allies, and Broken Tooth answers to the Ursine.',[
('The Raidbound Host|Sejuani keeps the initiative|in her own hands.','Disciplined raids|Use hunting parties, stores and|raids to sustain the warband.','The law of strength|Her authority depends on feeding|the people who follow her.'),
('The Spiritbound Host|Draw greater strength from|the old powers.','The Bear’s price|Weigh the demands of the wild|against dissent in the host.','A contested bargain|Sejuani still leads. Spiritual aid|comes with obligations.'),
('The Hard-Won Peace|Ask neighbouring clans|what terms they will accept.','Terms without submission|Negotiate while keeping the|warband’s right to refuse.','A conditional peace|Sejuani can offer an agreement.|Her neighbours decide their part.')],
'What if Sylas cannot deliver on a pact?',
'The separate military choice is between agreed support for Sylas and equipping the host with its own steel.|Neither choice puts Sylas in command of the Winter’s Claw.')
chart('FRO','Frostguard','Who should pay the price of keeping the Watchers asleep?',
'Lissandra rules from the Citadel','The Ice Children and Da’arvong are subjects. Trundle is a faction ally who commands his own warbands.',[
('Preserve the Vigil|Keep the existing chambers|and their sleeping prisoners.','The Keepers hold the line|Lissandra shares the sleepers’|nights beneath the ice.','The present burden|The prison still depends on the|same people keeping watch.'),
('Expand the Sanctum|Open another gallery and draw|more people into the dream.','More lives for more time|The wardens extend control over|who remains asleep.','The cost spreads|The policy can reach far beyond|the original prisoners.'),
('The Third Answer|Nunu and Willump offer a reason|to seek another way.','The Frozen Messiah|Lissandra must reach this point|in the boy’s story first.','Risk an awakening|Waking sleepers puts the prison|under greater strain.')],
'What if the elders learn what moves beneath the ice?',
'The Veil of Silence gives the Keepers control of the story. The Burden of Truth lets elders decide whether to send scouts.|The encounter with Nunu poses its own choice. Offer sanctuary or ask him to sacrifice Willump.')
chart('URS','Ursine','Can the old ways survive beside the hearths and forges of a changing north?',
'The Volibear commands the Ursine','Broken Tooth is an Ursine subject. Sejuani leads their wider alliance and has no claim to the Bear’s rites.',[
('Stormbringer Ascendant|Gather the faithful around|the Bear’s fury.','Cast Down the Walls|Challenge encroachment where|the host can reach and hold land.','The wild by force|Each wider war still requires|a separate decision.'),
('The Spirit-Walker’s Balance|Protect sacred places through|an agreement with other powers.','The Forge and the Storm|Ask Ornn for limited cooperation|or a boundary around his craft.','A pact with limits|Aid, mutual restraint or separate|sanctuaries can follow.')],
'What if Ornn refuses to help?',
'The Ursine can protect sanctuaries on their own. A refusal leaves the forge outside the Bear’s authority.|The spirit-walker offers another policy while the Volibear remains in command.')
chart('FRT','Frost Trolls','What makes Trundle a king once the other chieftains have seen his club?',
'Trundle rules the trolls','He belongs to Lissandra’s faction as an independent king. His bargain with the Ice Witch is at stake.',[
('The Witch and the King|Keep the bargain that helped|Trundle secure his position.','Name the price|Seek support from the Witch|while keeping the warbands.','An allied kingdom|Trundle answers for the bargain|to his own followers.'),
('A King Bows to No One|Assert that the warbands|answer to Trundle alone.','Test the oath|Prepare to feed and defend|the kingdom on its own.','A claim to sovereignty|The declaration leaves faction|membership unchanged by itself.'),
('A Kingdom Worth Ruling|Make the chiefs a bargain|that can survive the winter.','The common hunt|Feed rival bands and give them|a reason to stay together.','A lasting kingdom|Trundle’s authority rests on|keeping promises to the chiefs.')],
'What if Trundle repudiates the Witch but stays in her alliance?',
'The trolls can assert their own command while remaining military partners of the Frostguard.|The king’s political declaration and a diplomatic break are separate acts.')
chart('NTA','Notai','Who can promise a caravan safe passage without giving away the camps’ freedom?',
'The Notai govern their own camps','Their travelling musicians begin with regional access. The camps still have to secure protection on the road.',[
('Keep Our Own Counsel|Let the camps choose their|own routes and escorts.','Prepare the road|Plan passage without counting|on a partner’s answer.','Independent camps|The Notai carry the cost of|keeping their promises.'),
('Ask for Avarosan Shelter|Send a request to Ashe|while talks remain possible.','Consider the offer|Avarosa can decline. The camps|can reject the offered terms.','A guarantee if agreed|Ashe can guarantee the Notai|while the camps govern themselves.'),
('Invite the Neighbours|Ask Red Snow for military|passage in both directions.','Wait for Winterspike|Red Snow can agree, refuse or|leave the invitation unanswered.','A road compact|Both peoples keep their own|alliances and governments.')],
'What if no answer comes before the caravan moves?',
'The camps can prepare their own routes. A request alone gives them neither a guarantee nor a new partner.|The final account depends on the commitments actually secured along the road.')

def minor(tag,name,q,gov,context,paths,turn,answer):
 chart(tag,name,q,gov,context,paths,'What if '+turn+'?',answer,'WHO HAS AUTHORITY?')
minor('NBC','Northern Barbarian Clan','Where does Tryndamere’s authority end and Ashe’s begin?',
'Tryndamere leads the clan under Avarosa','The clan belongs to Ashe’s faction and is also her subject. Its own government still holds two states.',[
('Tryndamere|The clan has its own leader.','Frostborn Lake|The lake is the seat of the|clan’s government.','Cliffs of the Frostborn|The clan holds the cliffs as well|as the lake at the start.'),
('Ashe|Avarosa is the senior power.','The political bond|With No Step Back the two sides|begin in a personal union.','Without that expansion|The clan begins as an Avarosan|puppet instead.'),
('The clan’s warriors|One division starts in clan service.','The alliance|The warriors and Ashe’s forces|belong to the same coalition.','Separate command|Joining Ashe’s faction leaves the|clan’s division on its own rolls.')],
'Ashe needs the warriors away from the lake','Who protects the cliffs while the clan is away? Tryndamere must weigh his people’s defense against the senior partner’s call.|The opening settlement leaves the clan on the map under either form of subject rule.')
minor('MGT','Mother-Garde Tribe','Can Haldrina feed an alliance and still answer to her own valley?',
'Haldrina Veilfronde leads Mother-Garde','The Valley of the Warmother belongs to an independent member of Ashe’s faction.',[
('Haldrina|The Warmother leads a chiefdom.','The valley|Mother-Garde governs the only|state it owns.','Local responsibility|The households who live here|answer to their own government.'),
('Ashe|The Avarosans lead the faction.','Common defense|Mother-Garde begins inside|Ashe’s coalition.','Limits of the alliance|Ashe has no subject government|in the valley.'),
('The valley’s fighters|One division serves Mother-Garde.','A small defense force|A single deployment could take|the entire field force away.','The cost at home|Reinforcing another clan would|leave fewer defenders here.')],
'a second winter empties the coalition’s granaries','Should Haldrina promise supplies to Ashe before she knows how many households will need shelter in the valley?|The alliance makes that a question between governments. The valley remains under Haldrina.')
minor('STP','Stonepicks','Who decides where the coalition’s mountain fighters are needed most?',
'The Stonepicks govern the Frostbitten Tundra','The tribe starts in the Avarosan alliance and brings its own mountain training to the coalition.',[
('Tribal leadership|The local chiefdom holds the tundra.','One homeland|The tribe has a single state|to protect.','Its own government|The Stonepicks begin free of|Avarosan subject rule.'),
('Mountain fighters|Three divisions serve the tribe.','Specialist training|The tribe starts with a distinct|mountain training advantage.','A choice of deployment|Those fighters could guard home|or reinforce an allied approach.'),
('Ashe’s coalition|Ashe leads the wider alliance.','Shared interests|Avarosa wants to hold the passes|and defend its allies.','A limit on Ashe’s reach|The alliance leaves the tribe’s|territory in Stonepick hands.')],
'two passes need defending at once','Would the Stonepicks divide their mountain force, or insist that another ally cover the less familiar pass?|The political tension comes from the same soldiers being valuable both at home and far away.')
minor('RSW','Red Snow','Can Winterspike open its roads to the Notai without changing sides?',
'Red Snow holds Winterspike','The tribe is an independent ally of Ashe. A separate invitation can arrive from the Notai camps.',[
('Red Snow|The tribe keeps its own government.','Winterspike|Two divisions start in the service|of this one-state chiefdom.','The right to answer|Red Snow can refuse an eligible|Notai request for passage.'),
('The Notai|The camps can invite Red Snow.','A two-way road|Acceptance provides mutual|military access.','The limit of the bargain|Passage gives the camps no|authority over Winterspike.'),
('Avarosa|Ashe leads Red Snow’s faction.','An existing alliance|The road agreement can coexist|with Red Snow’s allegiance.','No transfer of loyalty|The Notai do not join Ashe’s|faction through this invitation.')],
'Red Snow leaves the invitation unanswered','The Notai have a 30-day response timer. They may have to plan their routes alone.|The passage decision belongs to the Notai diplomatic chain. Winterspike can answer without surrendering its alliance.')
minor('FOC','Frost-Oath Clan','How much room does Vrynna have to defend the lakes on her own terms?',
'Vrynna leads a subject of Sejuani','The clan holds the Freljord’s Pass and both shores represented by East and West Crater Lake.',[
('Vrynna|She heads the clan’s government.','East Crater Lake|The clan’s political centre lies|on the eastern side.','The local stake|A threat to the pass competes|with defense of the lakes.'),
('Sejuani|Winter’s Claw is the overlord.','Subject status|Together for Victory makes the|clan an integrated puppet.','Without that expansion|Sejuani retains authority through|an ordinary puppet relationship.'),
('The host|The clan joins Sejuani’s faction.','Three divisions|The clan begins with its own|force of warriors.','A wider commitment|The same troops may be needed|on the host’s other fronts.')],
'Sejuani calls the warriors away from the pass','Would Vrynna press to keep a reserve at the lakes, even if it weakened the wider host?|The political constraint is the subject relationship. Vrynna’s own command does not confer independence.')
minor('BKT','Broken Tooth','Who speaks for the coast when Sejuani and the Bear want different things?',
'Broken Tooth follows the cult of the Volibear','The tribe has an Ursine overlord and belongs to the military faction led by Winter’s Claw.',[
('The local cult|A religious government holds|the Ice Sea Coastline.','One division|The tribe’s opening force is|organized around shamans.','The coast|Every commitment draws on the|same local defenders.'),
('The Volibear|The Ursine hold direct authority.','Subject rule|Broken Tooth begins as an|Ursine puppet.','The spiritual claim|The local faith and the governing|overlord both point to the Bear.'),
('Sejuani|Winter’s Claw leads the faction.','The military tie|Broken Tooth and the Ursine|both belong to her alliance.','The limit of faction rule|Sejuani does not become the|tribe’s overlord by leading it.')],
'the host needs an escort during an Ursine gathering','Which obligation would the shamans honour first, service to the Bear or the call of an allied warband?|The answer matters because Broken Tooth has one division and two different sources of authority.')
minor('ICC','Ice Children','Whose soldiers may cross the land, and whose orders bind its people?',
'The Ice Children answer to the Frostguard','The tribe holds Upper Ridgeback and the Avarosan Ruins under a religious government loyal to the Frostguard.',[
('The Ice Children|The local government holds|two states.','Upper Ridgeback|This is the seat of the tribe’s|government.','Avarosan Ruins|Despite their name, the ruins|belong to the Ice Children.'),
('Lissandra|The Frostguard rules the subject.','Two ties|The Ice Children are both a puppet|and a member of her faction.','Political authority|Lissandra remains the overlord|when foreign troops cross.'),
('Winter’s Claw|Sejuani has a passage arrangement.','Reciprocal access|Both sides begin with military|access to the other’s territory.','Access has limits|Winter’s Claw gains neither the|ruins nor the subject relationship.')],
'the road is needed by two rival hosts','The tribe starts hostile toward Avarosa. Would it treat an Avarosan request as it treats Sejuani’s existing access?|A road agreement and a change of government would be two different settlements.')
minor('DAV','Da’arvong','How much of Lissandra’s policy can Yrsa explain to her own coast?',
'Yrsa Halldóttir governs under the Frostguard','Da’arvong is a subject and faction member of Lissandra’s government.',[
('Yrsa Halldóttir|A named leader governs the coast.','Local authority|The Da’arvongi Coast is the|tribe’s only state.','A local audience|People here can look to Yrsa for|an account of events inland.'),
('Lissandra|She holds power over Da’arvong.','Religious allegiance|The coastal government follows|the Frostguard cult.','The weight of secrecy|The Citadel decides how much|of the danger it will reveal.'),
('Coastal warriors|Two divisions serve Da’arvong.','Shared defense|The coast belongs to the|Frostguard faction.','A question of trust|The Citadel’s need for scouts|could compete with coastal duty.')],
'Yrsa is asked for scouts without being told why','Would she spend her own credibility defending the Citadel’s silence, or press for the elders to hear the truth?|Lissandra’s tree contains the choice over disclosure. Yrsa begins on the receiving end of that policy.')
minor('LFR','Lokfari','What would persuade a free tribe with three territories to accept a larger power’s terms?',
'Lokfari governs from the Western Basin','Rygann, the Lokfari Plains and the Western Basin all begin in Lokfari hands.',[
('The chiefdom|The Western Basin is the capital.','Rygann|The local government also holds|the settlement at Rygann.','The plains|Lokfari already owns the plains|at the opening of 990.'),
('The tribal force|Three divisions serve Lokfari.','Three territories|The plains, basin and Rygann|all need protection.','A military trade-off|Concentrating the force in one|place leaves the others thinner.'),
('Outside powers|No faction leads Lokfari at the start.','Independent rule|Neither Ashe nor Sejuani begins|as the tribe’s overlord.','Room to bargain|Any alliance would change the|terms of the opening settlement.')],
'a Warmother offers to guard the plains','Would the tribe welcome allied defenders if it also had to supply them through winter?|The issue is who may defend land the tribe already owns. There is no opening reconquest to undertake here.')
minor('SWF','Snow Followers','Can the Ridgeback remain politically independent when neighbouring roads serve larger powers?',
'The Snow Followers hold the Ridgeback Mountains','The chiefdom begins outside the northern factions and has no overlord.',[
('Local leadership|The tribe governs from the mountains.','One state|Its seat and its entire territorial|base share the same ground.','The local priority|Losing the mountains would leave|no second state to fall back on.'),
('Mountain defenders|Two divisions serve the tribe.','The price of an escort|Sending one division elsewhere|would commit half the formations.','A choice of obligations|Foreign service competes with|the defense of the home ground.'),
('The Ice Children|Upper Ridgeback belongs to a|different government.','A different allegiance|The Ice Children answer to the|Frostguard and admit the Claw.','A separate decision|Their access agreement grants no|rights over the Snow Followers.')],
'a passing host expects the same welcome on both ridges','Would the Snow Followers ask for a guarantee before letting a host through, or keep the mountains closed?|Two lands share the Ridgeback name. Only one of their governments answers to Lissandra.')
minor('VLR','Valar','How does a one-state tribe keep its independence when a larger coalition offers protection?',
'Valar governs itself','The tribe starts with one state, one division and no faction allegiance.',[
('The chiefdom|Local leadership holds Valar.','One political centre|The capital and the tribe’s only|state share a name.','A direct risk|An attack on the homeland puts|the government itself at risk.'),
('The tribal warriors|One division serves the chiefdom.','The cost of a pledge|A full division sent abroad takes|the whole opening field force.','The question at home|Who would defend Valar until|its warriors returned?'),
('The great factions|No outside power begins as overlord.','Freedom to negotiate|Ashe, Sejuani and Lissandra all|begin outside Valar’s government.','The cost of independence|Valar begins without the backing|of their military factions.')],
'a neighbour offers soldiers in exchange for a permanent oath','Would a promise of aid be worth giving another government a voice in where Valar’s only division fights?|The opening gives Valar a free choice of allegiance and very little military room for error.')
chart('990','Freljord’s four unlanded peoples','Who holds their homelands at the opening of the campaign?',
'Four peoples retain cores under other governments','A core marks territory associated with a people. It gives them no government on the map in 990.',[
('Ebrataal|EBT','Lesser Sacred Sites|State 255','Winter’s Claw|Sejuani holds the land|at the start.'),
('Stone Tooth|STT','Winter’s Bay and|the Western Ridgeback|States 256 and 270','Winter’s Claw|Both states begin under|Sejuani’s rule.'),
('Ice Veins|ICV','River of True Ice|State 272','Avarosa|Ashe’s government holds|the river.'),
('Ramshara|YET','Yeti Caves|State 260','Frostguard|Lissandra’s government|holds the caves.')],
'What if Trundle demands the Yeti Caves?',
'He can ask the Frostguard to transfer the caves or press a claim. A claim alone starts no war.|A change of owner would still leave a separate question. Who, if anyone, would govern on behalf of Ramshara?', 'CORE TERRITORIES')
g.save()
doc=mu.open(path)
assert len(doc)==len(set(tags))==18
assert set(tags[:-1])==set('AVA WIN FRO URS FRT NTA BKT DAV FOC ICC LFR MGT NBC RSW STP SWF VLR'.split())
for i,p in enumerate(doc):
 assert not p.get_images() and abs(p.rect.width-W)<.01 and abs(p.rect.height-H)<.01
 assert all(20<x[0] and x[2]<W-20 and 15<x[1] and x[3]<H-15 for x in p.get_text('words'))
 for b in p.get_text('dict')['blocks']:
  for l in b['lines']:
   for s in l['spans']:assert s['size']>=9.4 and s['color']==0
print(len(doc),len(doc.get_toc()),path.stat().st_size)
