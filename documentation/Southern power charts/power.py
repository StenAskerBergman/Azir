from pathlib import Path
src=Path('documentation/Freljord 990/Charts/power.py').read_text('utf8').split("chart('AVA'")[0]
exec(src.replace('Freljord - Who holds power.pdf','Shurima and the southern coast - Who holds power.pdf').replace('Freljord •','Shurima and the southern coast •').replace(' /  18',' /  17').replace("text(W/2,26,'AZIR    /    FRELJORD"+src.split("text(W/2,26,'AZIR    /    FRELJORD")[1].split('\n')[0],"text(W/2,26,'AZIR     /     990      •      '+foot,780,9.5)"))
def page(tag,name,q,gov,context,paths,turn,answer,cap='CHOOSE ONE',source='National focus tree and political events'):
 global foot
 foot=source
 chart(tag,name,q,gov,context,paths,turn,answer,cap)
page('IXT','Ixtal','Who has the right to open the roads to Ixaocan?',
'Skarner leads the Yun Tal','The founder treats the approaches as a danger. Qiyana wants the prefectures to help decide who enters.',[
('Skarner’s wardens|Close the inner routes and|guard the cardinal arcology.','Reassert isolation|Keep reserves ready and the|archives under seal.','The founder’s authority|The wardens defend Ixaocan|under Skarner’s direction.'),
('The Yun Tal Accord|Seek both signatures before|the hearing closes.','Divide responsibility|Skarner can seal the approaches.|Qiyana handles the frontier.','The council keeps a veto|Foreign agreements still need|the consent of the Yun Tal.'),
('Qiyana’s challenge|Rally the prefectures behind|her bid for the high seat.','A divided council|The wardens and prefectures|can take opposing sides.','If Qiyana prevails|As empress, she must decide how|much voice her supporters retain.')],
'What if the hearing fails?','A failed compromise can leave the dispute to armed supporters. Backing a challenge alone does not make Qiyana empress.|A separate route lets Skarner and the prefectures test a shared watch after hearing witnesses.','COMPETING SETTLEMENTS')
page('SHU','Empire of Shurima','Does the restored empire belong to the emperor who returned or the heir who survived?',
'Azir leads the restored empire','Xerath has already opened a civil war. The succession determines who speaks for the throne during it.',[
('Emperor Azir|Confirm the returned emperor|through the succession event.','The lost decree|Azir can publish his declaration|of emancipation in the districts.','An imperial precedent|Families can invoke the decree|even after a change of ruler.'),
('Empress Sivir|The succession event can give|the throne to Azir’s descendant.','A real transfer of office|Azir loses his imperial leadership|role and Sivir takes it.','A different sovereign|Neighbours such as Nazumah|can recognize Sivir’s claim.')],
'What if the empire wins the war and its neighbours still refuse to submit?',
'The throne can offer alliances, seek subject arrangements or demand annexation where the regional routes permit.|The succession settles who makes the demand. Each neighbour still has its own interests and terms.')
page('NAZ','Nazumah','Can K’Sante secure the city without letting an emperor decide its future?',
'K’Sante leads the hunters','The elders and Tope are present in Nazumah. Shurima’s succession gives the city a diplomatic choice.',[
('Recognize Azir|Take the friendly course with|Shurima under Azir.','Imperial recognition|Accept his claim as the basis|for closer relations.','The cost of friendship|Relations with Xerath worsen.|K’Sante remains in office.'),
('Recognize Sivir|Take the friendly course if|Sivir holds the throne.','A different claim|Deal with the empress as the|sovereign of Shurima.','Local authority|Recognition leaves Nazumah’s|leadership in place.'),
('Common Cause|Oppose the empire’s claims|through the hostile course.','Find common ground|Other opponents of Shurima|have a reason to cooperate.','A dangerous opening|Relations with Xerath improve|without giving him the city.')],
'What if Shurima asks for more than recognition?',
'An alliance, submission and annexation are distinct imperial demands. Recognizing a sovereign does not deliver the city.|The hunters can also face a separate dispute over how broadly Nazumah should recruit.','EXCLUSIVE POSITIONS','Nazumah’s dedicated focus tree requires Waking the Tiger')
page('XER','Xerath’s Order','Who commands the rebellion when the alliance between Xerath and Renekton breaks down?',
'Xerath leads a government of mages','The Order starts at war with Azir. Renekton commands a rival following inside the same camp.',[
('Xerath’s conquest|Keep the uprising centred on|Xerath’s claim to power.','The commanders’ pact|Gather followers and pursue|the Baccai ritual.','Mage rule continues|Xerath can press his ambition|to seize the Sun Throne.'),
('Renekton’s conquest|Choose Renekton in the contest|for leadership.','A change of government|The leadership event installs him|and establishes a chiefdom.','Power through the warbands|Renekton’s followers can pursue|the Blood Pact.')],
'What if the commanders bind themselves by blood?',
'The Blood Pact excludes Brutal Slavery. The choice over forced labour has consequences beyond the identity of the ruler.|Renekton’s later transformation depends on conquest. Taking command alone cannot bring it about.')
page('ICA','Icathia','If the survivors defeat the cult, what kind of country will they restore?',
'Icathia begins inside the country ruled by Malzahar','The separate royalist Icathian government owns no land. The resistance fights from within the same campaign.',[
('Organize resistance|Reject the Void and gather|survivors on secure ground.','Zilean and the survivors|Recover old knowledge and|fight for the city of Icathia.','Control of the city|Restoration requires full control|of Icathia itself.'),
('A mandate for mages|Build majority support for|rule by mages.','Restoration|A mage majority puts the mages|in government at restoration.','The new institutions|The survivors can pursue the|Grand Wizard Council.'),
('A royalist mandate|Build majority support for|royal government.','Restoration|A royalist majority can install|royalist government instead.','The claim of Axamuk|Ritual and public memory offer|a basis for renewed authority.')],
'What if neither faction has a majority?',
'Restoration can still proceed once Desolation has lost power and the city is held. The existing government then remains.|The restored country takes the Icathian identity. The focus does not release a second state.','RESISTANCE AND RESTORATION','Icathia and the Void share the VOI campaign. The next sheet follows the cult.')
page('VOI','The Void','Will the people around the Rupture follow Malzahar or fight for a mortal future?',
'Malzahar leads the Desolation government','The campaign opens under the name Icathia. Bel’Veth is present, while Zilean can rally the opposition.',[
('Embrace the Void|Accept the prophet’s promise|and take the Void identity.','A cult under arms|Raise Voidborn soldiers, perform|rituals and spread the faith.','Rule by obedience|The cult can subjugate resisters|and pacify the countryside.'),
('Resist the Void|Organize survivors who reject|the prophet’s authority.','A rival government|A civil war can put the player|on the side of the mages.','A route back to Icathia|Secure the city and meet the|conditions for restoration.')],
'What if the Void is contained?',
'The survivors can seek time through deference or assert an independent voice among their neighbours.|Neither policy automatically places a particular champion on the throne. See the Icathia sheet for restoration.','CHOOSE ONE','Two sides of the VOI campaign    /    The Rupture and Icathia start under one government')
page('ZAU','Zaun','Who can keep the air shafts running when the foundries run out of money?',
'Vander governs Zaun under Piltover','Zaun starts as Piltover’s subject. Ward stewards and Glasc Industries compete for control of everyday services.',[
('The Ward Compact|Give neighbourhood stewards|seats on the maintenance board.','Local workshops|Ekko’s apprentices and ward|engineers build repair capacity.','A voice for the Lanes|Vander can keep office while|the wards organize services.'),
('Glasc credit|Let Renata finance foundries|short of working capital.','Receivership|Control of procurement gives|Glasc leverage over votes.','Renata’s Directorate|With receivership and oligarchy|in place, Renata can take office.')],
'What if the wards keep the majority?',
'Credit alone cannot install Renata. Her directorate needs the foundries in receivership.|The struggle over who leads Zaun is separate from the question of who controls the relationship with Piltover.')
page('PLT','Piltover','Who gets to decide which inventions leave the Academy and reach the workshops?',
'The Council governs Piltover','The Council holds political office. The Academy and Clan Ferros compete to set the terms of licensed production.',[
('Open the Patent Register|Allow workshops to bid without|a sponsoring clan.','Academy licensing|Jayce and the delegates want|designs to travel between labs.','Public warrants|A licensing council can extend|access beyond the great houses.'),
('The Ferros Concession|Give Camille’s house first claim|on licensed production.','The concession board|Concentrate supply orders while|rivals lose access.','Council prerogative|Ferros can seek authority over|purchasing from the Council.')],
'What if one house controls both crystals and licences?',
'Clan Ferros already administers Crystal Scar. A concession could give it influence over both raw materials and production.|The concession itself leaves the Council in office. Neither Camille nor Jayce automatically becomes head of state.')
page('AUR','Aurma','Does a captain owe more to family or to the person who keeps a bargain?',
'Royal court    /    Mistress Arathmae and Qaalinn','Both have royal leader entries. The opening ruler needs in-game confirmation. Captains trade with Piltover and Noxus.',[
('Blood Is Thicker than Water|Give established family ties|priority in commerce.','Trusted partners|Use familiar names to keep|distant markets open.','A family advantage|A merchant with connections|has a stronger claim to cargo.'),
('Boats Run on Water, Not Blood|Judge partners by the terms|they can honour.','Commercial agreements|Let reliable merchants compete|without a family connection.','A wider market|The crown can cultivate trading|partners beyond its relatives.')],
'What if the captains want wealth by force?','Sea of Profit invests in workshops. Sea of Blood rallies captains for aggression at the risk of unrest.|A further choice pits raiding experience against industrial sea power. These choices leave the monarchy in office.')
page('MUD','Mudtown','Who can sign for the town when the mayor’s chair stands empty?',
'The Local Council has called an election','Three candidates seek office. The separate choice of a foreign charter still requires an answer from the proposed patron.',[
('Rafael Quintero|Dock guilds back a magistrate|who keeps cargo moving.','Democratic government|The council can elect Quintero|to fill the empty chair.','The free town argument|Trade with both ports and put|local defense in the town’s hands.'),
('Esteban Carbajal|A brickworks owner sees safety|in Piltover’s purchasing power.','Commercial oligarchy|The council can elect a partner|of Clan Medarda.','The Medarda Charter|If Piltover accepts, Mudtown|becomes its subject.'),
('Dario “Lucky” Montoya|A waterfront creditor has allies|among armed captains.','Neutral government|The council can elect the owner|of the gambling parlours.','The Bilgewater Compact|If Bilgewater accepts, Mudtown|comes under its protection as a subject.')],
'What if the mayor’s preferred patron refuses?','Electing a mayor settles the office. It cannot bind an outside government to a charter.|The bottom row pairs each candidate with a political argument. The three foreign policies have their own exclusive choice.','MAYORAL CANDIDATES')
page('HAR','Harelport','Who decides how far an expedition can travel up the Serpentine?',
'Harbourmaster Mateo Valdivia governs the port','Pilots know the delta. Valdivia controls their licences, while Ixtal controls permission to cross its frontier.',[
('Harelport’s pilots|Survey the outer channels|and anchorages.','Local knowledge|Ask traders and river crews|what the water will allow.','The port’s authority|Expeditions depend on holding|and controlling Harelport.'),
('Ixtal’s wardens|Ask Ixtal for a guide and|a marked trail.','A limited permit|Send an unarmed party and|respect the guide’s limits.','The right to turn back|A guide can end the journey|before the party reaches its goal.'),
('Noxian authorities|Supply a survey party in return|for coastal charts.','An imperial commission|Noxus offers equipment for|the information it wants.','Valdivia’s decision|Harelport chooses whether to risk|an unauthorized inland survey.')],
'What if Noxus supplies the expedition and Ixtal refuses entry?','A commission buys charts and provisions. It gives the pilots no permission to cross the tree line.|The harbourmaster can keep the survey coastal or take responsibility for an unauthorized journey.','LIMITS OF AUTHORITY')
page('BLG','Bilgewater','How long can Captain Fortune keep the captains from fighting over the harbour?',
'Sarah Fortune holds an uneasy truce','After Gangplank’s flagship burned, the captains fought over the spoils. Fortune brokered a settlement.',[
('The captains|Their crews expect a share|of the port’s earnings.','An uneasy truce|Fortune keeps rivals together|while cooperation pays.','The political risk|A captain who sees a better deal|elsewhere has reason to defect.'),
('The bounty board|Anyone with money can post|a job for a willing crew.','Justice for hire|A reward can settle a dispute|where common law is weak.','A limit on Fortune|She governs a port where others|can also buy armed support.'),
('The Slaughter Docks|Hunters bring in sea serpents|for meat, oil and bone.','The harbour economy|Crews and cranes also keep|the city’s ships afloat.','Power on the waterfront|Captains depend on the people|who can repair their hulls.')],
'What if Mudtown offers its harbour in exchange for protection?','Bilgewater can accept the compact and gain a subject or turn it down. The offer originates in Mudtown.|Would the captains defend another port if the cost threatened Fortune’s truce?','SOURCES OF POWER','Opening government, national spirits and Mudtown’s compact')
page('CRY','Crystal Scar','Who should spend the wealth that leaves the valley under the Ferros seal?',
'Clan Ferros administers the Scar for Piltover','The Ferros council controls the mine, docks and treasury. Piltover begins as the governing power above it.',[
('Loyal to the City|Reaffirm Piltover’s charter|over the mining colony.','Piltover investment|Ask the Council to commit|capital to the Scar.','A stronger charter|The house keeps its position|through backing from the city.'),
('Merchant Autonomy|Let local traders influence|how the proceeds are spent.','Free Port of the Scar|Open the harbour to ships|under other flags.','More local discretion|Merchants gain autonomy while|the subject relationship can persist.')],
'What if the port opens to every flag?','The free port increases autonomy without automatically declaring independence.|The opening uses colonial status with Together for Victory and a puppet relationship otherwise.')
page('KAL','Kalamandian Dominion','Can the last Shuriman prince govern a pass whose trade depends on Noxus?',
'The Prince rules Kalamanda','The Dominion holds Kalamandi Pass. Its merchants depend on trade through surrounding Noxian holdings.',[
('The Prince|The starting government rests|with the last Shuriman prince.','Control of the pass|The Dominion governs its own|single state.','A fragile independence|The Prince can issue orders at|home but cannot dictate demand.'),
('The traders|A rival political leadership|represents commerce.','The cost of prosperity|Merchants sell what powerful|neighbours demand.','Commercial pressure|The traders have influence without|holding the opening government.'),
('Noxian garrisons|Imperial holdings surround|the city’s trade.','Pressure on buyers|A merchant must consider who|can still reach the market.','Influence from outside|Economic dependence gives Noxus|leverage over a separate state.')],
'What if the Prince refuses a Noxian order?','Could the merchants find another buyer before the pass loses its trade?|Shurima can count the pass toward its harbour programme if it gains control. The imperial ambition alone gives it no land.','SOURCES OF POWER','Opening government and trade dependence    /    Hypothetical dilemma')
page('NAS','Harbor of Nashramae','Can Akshan protect a city whose customers can dictate what it sells?',
'Akshan heads the harbour government','Nashramae holds the Northern Territory. Noxian garrisons and colonial holdings constrain its trade.',[
('Akshan|Shadya entrusted him with her|weapon and a duty to Shurima.','A personal obligation|Her charge concerns protection|against the forces of undeath.','An office in 990|The campaign also places him|in charge of the harbour.'),
('The merchants|The harbour survives by|selling to many customers.','The price of access|Powerful neighbours can shape|what the city must sell.','Domestic pressure|Traders have reason to resist|a break with their buyers.'),
('The empires|Noxian holdings constrain trade.|Shurima wants coastal access.','The Northern Territory|Its control can help Shurima|rebuild its harbours.','The opening boundary|Nashramae still owns the territory|when the campaign begins.')],
'What if defending Shurima threatens the harbour’s trade?','Would Akshan risk retaliation against the merchants to honour Shadya’s charge?|His personal duty gives the emperor no automatic right to govern the port.','COMPETING OBLIGATIONS','Opening government and trade dependence    /    Hypothetical dilemma')
page('SHK','Shakkal','Will the camps elect a government, expand their territory or reclaim an Icathian identity?',
'Vuati leads the bands','The captains expect supplies and rewards. Their early argument over raiding gives way to four rival political projects.',[
('Shakkal Republic|Build a case for a new|government in the camps.','Proclaim the republic|The proclamation triggers|a change of leadership.','Rasha takes office|Democratic rule replaces|Vuati’s regime.'),
('Greater Shakkal|Invoke ancestral ties|to unite the bands.','Expand the ranks|Recruit another 5,000|for the cause.','A larger ambition|The bands adopt a new|national identity.'),
('Icathia Alliance|Build support for links|with Icathia.','Heritage Compact|An independent Shakkal|can pursue a new bloc.','A diplomatic claim|The compact leaves the|question of partners open.'),
('Icathia Reborn|Make Icathian heritage|the basis of government.','A revival|Adopt a new identity and|expand research.','A rival claim|A new name alone cannot|deliver Icathia’s territory.')],
'What if the camps reject raiding but disagree on a successor?','The opening choice over raiding does not by itself elect Rasha. The republic requires a separate proclamation.|The three other projects exclude the republic and each other.')
page('KUM','Kumangra','How much should Kumangra’s traders tell Ixtal about the approaches to the jungle?',
'Tonnika Cazworth leads a government of mages','Kumangra holds its namesake territory, the Outer Wilderness and Upper Kumungu. Ixtal can ask for a route report.',[
('Share the report|Give the Yun Tal observations|from traders who use the routes.','Local expertise|Ixtal’s wardens can plan movement|outside the arcologies.','A limited exchange|The report transfers knowledge.|It grants no right to enter Ixaocan.'),
('Decline the request|Keep the traders’ knowledge|within Kumangra.','Ixtal’s alternative|The wardens survey what they|can reach on their own.','The limits of refusal|Kumangra can withhold its help|but cannot stop a local survey.')],
'What if sharing a route makes the traders less valuable?','Would Cazworth trade the advantage of knowing the approaches for a closer relationship with the Yun Tal?|Kumangra decides what to disclose. Ixtal retains control of entry to its arcologies.','IF IXTAL ASKS','Kumangra’s opening government and the Ixtali route report event')
g.save()
doc=mu.open(path)
assert len(doc)==len(set(tags))==17
for p in doc:
 assert not p.get_images() and abs(p.rect.width-W)<.01 and abs(p.rect.height-H)<.01
 for b in p.get_text('dict')['blocks']:
  for l in b['lines']:
   for s in l['spans']:
    assert s['color']==0
    if s['size']<9.3:print('fix',s['text'])
print(len(doc),len(doc.get_toc()),path.stat().st_size)

