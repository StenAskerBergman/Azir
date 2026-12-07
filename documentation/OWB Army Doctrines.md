# Old World Blues army doctrines

OWB 5.1.13 places these five doctrines side by side. Each opening technology excludes the other four. The tables follow the screen from left to right and each tree from top to bottom. Titles, descriptions and hover text use OWB’s English wording. Color codes are omitted and stockpile expressions retain their source placeholders.

In each graph, arrows follow research paths and dotted lines between alternatives mark exclusive choices. Boxes marked *External* connect additional prerequisites from other research pages.

Owning **Portable Radios** or **Robotic Commander Proxies** blocks selection of each opening technology. Portable Radios also blocks **Mechanised Forces** in Conventional Warfare.

## Automated Warfare

It was Man that failed the old world; not its creations. Robots fight better, faster, and for longer than regular soldiers. Better still - robots have no conscience.

| Branch caption | Hover text |
| --- | --- |
| Quantity | Quality and combat ability are second to overwhelming force—mass robot assaults are preferable. |
| Quality | Greater emphasis on combat effectiveness will allow us to make better use of limited resources. |
| Wasteland Autonomy | Autonomous robots capable of complex problem solving, self repairs, and repairing other standardised units are the key to victory. |
| Direct Control | Direct control over our robot forces will ensure total victory over our enemies in battle |

| Left | Centre | Right |
| --- | --- | --- |
|  | **Automated Warfare**<br>Automated Warfare focuses on sending machines, not men, at the enemy. Men are squishy, robots are not. |  |
|  | **Human Targeting Firmware**<br>While much sturdier in combat than their human counterparts, robots do not possess the innate ability to differentiate between friend and foe easily. The inclusion of advanced targeting firmware will make our robots even deadlier. |  |
|  | **Dynamic Tactics Integration**<br>Robots capable of assaulting enemy positions effectively are good—but not good enough. Implementing squad tactics into their movements and making them work in conjunction with other forces is the next step. |  |
| **Automated Distribution**<br>While normally difficult to maintain across vast distances, the use of robots as our supply chains ensures supplies always arrive on time. | **Robotic Commander Proxies**<br>With versatile information networks, robot commanders can share information to and from their armies instantaneously. Robotic support companies can also aid in further organization. | **Field Maintenance**<br>It can be difficult to bring units back from the field for repairs during long campaigns. Rather than waiting, or allowing our units to continue the fight while damaged, we can give them the ability to repair each other. |
| **Rushed Production**<br>It's essential for our units to reach the frontlines as quickly as possible. In order to keep our armies on the move we must sacrifice quality in return for faster construction speeds. | **Information Relays**<br>With robots designated as information relay points, we can even further our armies organization and efficiency. | **The Flesh is Weak**<br>Human combatants simply can't compare to robots in one-on-one engagements. Utilizing extensive internal scans of the human body will allow our robots to know exactly where to shoot for maximum injury. |
| **Self Replicating Machinery**<br>Simply producing robots in factories isn't good enough. Our forces should be capable of scavenging, repurposing enemy equipment, and tearing apart buildings for resources to create copies of themselves. | **Robust Network**<br>Our network now allows us to get information from one side of the battlefield to the other in an instant. With superior organization we can become a truly formidable force. | **Refined Construction**<br>Weapons like anti-materiel rifles and explosives make our units vulnerable. By incorporating sturdier materiels into our construction methods we can mitigate the effect of these deadly weapons. |
|  | **Combat Simulations**<br>Having the upper hand in combat isn't enough. We need our victory to be unquestionable. Every piece of information, every variable, will be fed into our very own ZAX—we will know the outcome before the battle begins. |  |
| **Standardised Blueprints**<br>It's not enough to have robots use the same components, every unit must be built identically and kept that way during maintenance. Standardisation allows for faster construction, faster repairs, and faster salvaging of broken units. |  | **War Games**<br>Despite utilizing advanced targeting firmware, our robots are not as dynamic in battle as we need them to be. Rather than creating new firmware we can enable direct control of our forces via VR simulators. For our enemies, the only winning move is not to play. |
| **Networked AI**<br>Simple intelligence is easy to program, but fully autonomous AI is another matter entirely. We can give all of our robots an AI firmware upgrade, making them smarter, more autonomous, and even giving them true personalities. Over time these personalities might diverge, but their hive mind network should prevent rogue units. |  | **Human Commanders**<br>Introducing humans into our machine network has resulted in increased combat effectiveness at the cost of self preservation. If we use our human pilots as commanders rather than just footsoldiers, we will be able to implement and execute much deadlier tactics mid battle. |
| **Internal Replicators**<br>Building off of our standardised construction and autonomous units, we can give our robots the ability to make self repairs internally. This incredibly advanced technology makes them studier and less reliant on supply chains. |  | **Age of the Machine**<br>The need for human combatants is behind us. We are capable of producing and deploying vast robotic armies, whose commanders sit hundreds of miles away, piloting their units remotely. Our robots are the be-all and end-all of ground forces. |

| Technology | Additional effect text |
| --- | --- |
| Robotic Commander Proxies | Taking this doctrine tech will lock us out from swapping to another kind of doctrine in the future. |
| Information Relays | This doctrine will unlock the ability to equip our divisions with a second attachment of CnC robots! |
| Robust Network | This doctrine will unlock the ability to equip our divisions with a third attachment of CnC robots! |

```mermaid
flowchart TD
  automated_warfare["Automated Warfare"]
  combat_protocols["Human Targeting Firmware"]
  advanced_combat_protocols["Dynamic Tactics Integration"]
  automated_distribution["Automated Distribution"]
  advanced_cnc_focus_doctrine["Robotic Commander Proxies"]
  field_maintenance["Field Maintenance"]
  rushed_production["Rushed Production"]
  advanced_cnc_focus_doctrine_2["Information Relays"]
  the_flesh_is_weak["The Flesh is Weak"]
  self_replicating_machinery["Self Replicating Machinery"]
  advanced_cnc_focus_doctrine_3["Robust Network"]
  refined_construction["Refined Construction"]
  combat_simulations["Combat Simulations"]
  standardised_blueprints["Standardised Blueprints"]
  offensive_protocols_doctrine["War Games"]
  networked_ai["Networked AI"]
  iron_fist["Human Commanders"]
  internal_replicators["Internal Replicators"]
  age_of_the_machine["Age of the Machine"]
  robot_command_equipment_tech_1["External · CnC-Bot"]
  automated_warfare --> combat_protocols
  combat_protocols --> advanced_combat_protocols
  advanced_combat_protocols --> automated_distribution
  advanced_combat_protocols --> field_maintenance
  advanced_combat_protocols --> advanced_cnc_focus_doctrine
  automated_distribution --> rushed_production
  advanced_cnc_focus_doctrine --> advanced_cnc_focus_doctrine_2
  robot_command_equipment_tech_1 --> advanced_cnc_focus_doctrine
  field_maintenance --> the_flesh_is_weak
  rushed_production --> self_replicating_machinery
  advanced_cnc_focus_doctrine_2 --> advanced_cnc_focus_doctrine_3
  robot_command_equipment_tech_1 --> advanced_cnc_focus_doctrine_2
  the_flesh_is_weak --> refined_construction
  self_replicating_machinery --> combat_simulations
  robot_command_equipment_tech_1 --> advanced_cnc_focus_doctrine_3
  refined_construction --> combat_simulations
  combat_simulations --> offensive_protocols_doctrine
  combat_simulations --> standardised_blueprints
  standardised_blueprints --> networked_ai
  offensive_protocols_doctrine --> iron_fist
  networked_ai --> internal_replicators
  iron_fist --> age_of_the_machine
  automated_distribution -.- field_maintenance
  offensive_protocols_doctrine -.- standardised_blueprints
```

## Refined Warfare

The Old World didn't end because of inferior tactics; it bathed in nuclear fire because it could not apply these tactics effectively.

| Branch caption | Hover text |
| --- | --- |
| Flexibility of Movement | An army capable of attacking on the move requires great discipline, but gains superiority in most engagements. |
| Flexibility of<br> Command | Close integration of support and frontline units, as well as a more flexible command structure, allow our units to operate more effectively in the field. |
| Purity | Radicalisation of our forces into a puritan belief system will enable us to utilise more brutal tactics without risking insurrection. |
| Principle | Corruption was rife in the Old World—but we are different. Technology is dangerous, it destroyed the world one before, and we cannot allow it to do so again. |

| Left | Centre | Right |
| --- | --- | --- |
|  | **Refined Warfare**<br>Limited manpower and expensive equipment costs necessitate careful action. Knowing which men to use, when to use them, and how to effectively retreat from battle is key to our success in war. |  |
|  | **Concentration of Force**<br>Scarcity of resources and Men requires us to be sure of every offensive action. When attacking any enemy we cannot take them lightly. We must strike decisively, in a combined effort, and leave no room for survival. |  |
|  | **Rapid Deployment**<br>Creating a small "Rapid Deployment Force" isn't good enough—our entire army must function like one. All of our forces will be drilled until they are the best of the best, capable of packing up, relocating, and redeploying at a moment's notice. |  |
| **Marching Fire**<br>Not only should our forces be capable of rapid deployment, but also of firing on the move. Machine gunners need to be capable of quickly moving from firing position to firing position as the main infantry force advances. |  | **Integrated Support**<br>Integration of support forces with frontline units will allow for more effective use of their equipment in battle, enabling tactics that require much greater cooperation between numerous squads. |
| **Hit-and-Run**<br>We don't always have the manpower for large scale assaults—or even small assaults against vast enemies—so instead we must opt for a different method of attack. Moving quickly to where the enemy is weakest, striking hard, and quickly retreating before they can punish our advance. |  | **Adaptive Chain of Command**<br>Despite our best efforts, sometimes people die. If a commander falls in the field their squad should be capable of picking up the pieces immediately, quickly choosing a replacement from amongst themselves for a battlefield promotion. |
|  | **Walking Tanks**<br>Power armour was one of the greatest military innovations produced before the Great War; and arguably serves its purpose even better in the post apocalypse. However, the trade-off for its combat prowess is the lengthy training time required to use it. |  |
| **Non-Discriminatory Targeting**<br>Our enemies are bogged down by their pathetic self imposed "morality," and this makes them vulnerable. No man is safe, no settlement shall remain unmolested. In our mission to purge the wasteland of its scum we will do anything and everything to disrupt and ultimately destroy our enemies. |  | **Recon Infiltration**<br>It's not enough to simply patrol our own land. Our forces must spread out across the wasteland in search of any and all technology, to keep all potentially dangerous devices out of the hands of fools. Our massive sphere of influence will make gathering tactical information much easier. |
| **Airborne Assaults**<br>Wastelanders have forgotten the fear of the skies, their dullard lives have never been threatened than anything more than pitiful mutant scum. Every wastelander will learn to fear the unmistakable sound of a Vertibird overheard—for it foretells the doom of any who happen upon the soldiers it deploys. |  | **Warrior Code**<br>We turned our back on the Old World because it turned its back on us. Science and technology went too far, the "geniuses" of the past never stopped to think "Is this too far?". It is our responsibility to ensure such monstrous science is never misused or recreated, and that it never harms humanity again. |
| **Scorched Earth**<br>What more do the scum of the wasteland have than their tiny settlements? We have no need for such things, they are worthless to us, and therefore they do not need to exist. We will tear down their settlements, burn down their homes, and salt the earth they so feebly attempted to cultivate. |  | **Combined Arms**<br>Power armour in of itself is not the be-all and end-all of ground combat. In fact, by itself, power armour can prove to be vulnerable. In order to counteract these issues, we should combine power armour and infantry more closely, creating mixed squads that make the best use of both forces. |
| **Shock and Awe**<br>Remorse is not a word in our vocabulary, and neither is mercy. Our troops don't have the time to check every silhouette—if it moves it dies. Our enemies cannot hope to defend themselves when the floors of their pathetic "outposts" are slick with the blood of their wives and children. |  | **Champions of Virtue**<br>Power armour is more than just a piece of equipment—it is a symbol. To our men in the field, serving alongside those in powered armour is a source of great comfort. They know that these men and women will stand and fight in the face of overwhelming odds to ensure their infantry counterparts can retreat safely. |

```mermaid
flowchart TD
  elite_army["Refined Warfare"]
  concentration_of_force["Concentration of Force"]
  speed_of_movement["Rapid Deployment"]
  walking_fire["Marching Fire"]
  integrated_support_doctrine["Integrated Support"]
  hit_and_run["Hit-and-Run"]
  adaptive_chain_of_command["Adaptive Chain of Command"]
  walking_tanks["Walking Tanks"]
  non_discriminatory_targeting["Non-Discriminatory Targeting"]
  recon_in_depth["Recon Infiltration"]
  airborne_assaults["Airborne Assaults"]
  warrior_code_doctrine["Warrior Code"]
  scorched_earth["Scorched Earth"]
  combined_arms_doctrine["Combined Arms"]
  shock_and_awe_doctrine["Shock and Awe"]
  brigades_of_steel["Champions of Virtue"]
  communication_engineering["External · Combat Language"]
  communication_engineering_1["External · Smoke Signals"]
  elite_army --> concentration_of_force
  concentration_of_force --> speed_of_movement
  speed_of_movement --> integrated_support_doctrine
  speed_of_movement --> walking_fire
  walking_fire --> hit_and_run
  integrated_support_doctrine --> adaptive_chain_of_command
  hit_and_run --> walking_tanks
  adaptive_chain_of_command --> walking_tanks
  walking_tanks --> non_discriminatory_targeting
  walking_tanks --> recon_in_depth
  non_discriminatory_targeting --> airborne_assaults
  recon_in_depth --> warrior_code_doctrine
  airborne_assaults --> scorched_earth
  warrior_code_doctrine --> combined_arms_doctrine
  scorched_earth --> shock_and_awe_doctrine
  communication_engineering --> scorched_earth
  communication_engineering_1 --> scorched_earth
  combined_arms_doctrine --> brigades_of_steel
  integrated_support_doctrine -.- walking_fire
  non_discriminatory_targeting -.- recon_in_depth
```

## Conventional Warfare

We don't need mechanised armour, super-weapons, or machines to fight for us. Men, with guns in their hands and discipline in their hearts, will bring us victory.

| Branch caption | Hover text |
| --- | --- |
| Mechanised Warfare | Vehicles offer numerous advantages over opponents in the field. Cover, superior firepower, and speed are all assets we will put to great effect. |
| Trooper Warfare | Infantry forces are capable of besting any foe—no matter how advanced. By drilling our Men thoroughly and teaching them how to work as one, we shall have the greatest army in America. |

| Left | Centre | Right |
| --- | --- | --- |
|  | **Conventional Warfare**<br>We're fighting not to decimate a population, or to strike at our enemy for being different than us—we're fighting to survive. Warfare isn't a way of life, it's a consequence of life, and we aim to make conflict as brief as possible. |  |
|  | **Battle Plans**<br>Old World armies would plan out their offensives well ahead of time in order to ensure a more complete victory. As mere settlers and survivors the need to plan attacks was minimal, but with a growing army and nation we find ourselves reliant on the lessons of the Old World. |  |
|  | **Field Fortifications**<br>Training our men in the design and construction of simple field fortifications will aid them during defensive operations, as well as increase overall organisation. This is due to the need for unit cohesion during construction. |  |
|  | **Coordinated Assault**<br>With the foundation of prior training well established in our military, we can begin to combine these techniques to great effect. Large scale land assaults where multiple armies cooperate to achieve an objective are now possible, allowing us to strike our enemies much more effectively. |  |
| **Mechanised Forces**<br>Motorised troops are the future of warfare. The Old World put them to great use in numerous engagements, and we can look to history in order to correctly apply these units in battle. |  | **Prepared Defence**<br>There is an art to the creation of cohesive defences. It's not enough to simply defend one area, our soldiers need to be capable of defending in depth and reacting to enemy advances. |
| **Concentrated Assault**<br>Utilising both armoured and infantry forces in conjunction will make our assaults much more effective, at the expense of our supply chain. |  | **Anti-Armour Tactics**<br>Infantry can accomplish many things, but the presence of armoured vehicles and power armour can disrupt operations significantly. Training our forces to effectively use anti-armour equipment will give them more of a fighting chance in the field. |
| **Motorised Deployment**<br>Even if the vast majority of our infantry doesn't make use of mechanised vehicles in combat, we should make extensive use of vehicles in order to move our units faster. |  | **Soldier Level Radio Integration**<br>If each and every soldier has a radio, then information can flow far more quickly and effectively to where it is needed. A centralized structure to coordinate is still necessary, but the increase in combat efficiency is more than worth the added need for additional gear. |
| **Armoured Assault**<br>Tanks are incredibly expensive to produce and restore but their combat effectiveness cannot be understated. They are true titans, capable of killing droves of men and other vehicles with ease. Integrating them into our assaults will make them much more potent. |  | **Suppressive Firepower**<br>If the enemy is constantly under fire, and our fireteams coordinate their barrages to allow for a continuous stream. Then nobody would ever dare poke his head out. |
| **Rapid Motorised Deployment**<br>Building off of our previous implementation of motorised deployment for our infantry, we can implement more robust schedules for our drivers to ensure that our units arrive to their destinations faster. |  | **Forward Fire-Base**<br>Forward Bases that allow our soldiers to have reinforced positions to fire from. Every unit we give access to these additional fortifications will have a far better chance of not just surviving incoming fire, but also returning it. Taking your cover with you, when there is no suitable one around, helps drastically. |
| **Coordinated Onslaught**<br>Our army has become a complex mechanised outfit thanks to our effort, and now we can finally utilise all of this preparation. Massive assaults composed of mechanised infantry, breakthroughs spearheaded by tanks, and rapid reinforcement via the use of motorised redeployment. |  | **Rapid Redeployment**<br>Forward Bases are hard to relocate, but with enough thought put into the logistical challenges of it? We might even be able to have them move at the same pace as the rest of our army. |

| Technology | Additional effect text |
| --- | --- |
| Prepared Defence | Taking this doctrine tech will lock us out from swapping to another kind of doctrine in the future. |
| Prepared Defence | We can now begin the production of radio equipment, which can later be deployed to our units. This will improve the performance of our troops in battle, but will also make them require further factory investment. |
| Soldier Level Radio Integration | All of our infantry and special forces units will now require radio equipment to coordinate better with one another, increasing their combat ability. Not having the radios available when we finish this doctrine will not majorly impact their performance. |
| Soldier Level Radio Integration | All affected units will require 5 more Radios per battalion (Total Stockpile/Total Need [?radios_stored&#124;R0]/[?total_unit&#124;R0]) |
| Forward Fire-Base | This doctrinal shift will allow us to build mobile fortifications. Forward firebases are a unique support unit, which gives great defensive benefits at the cost of mobility, we will have to construct them though. |

```mermaid
flowchart TD
  grand_army["Conventional Warfare"]
  grand_battle_plan_owb["Battle Plans"]
  fortified_positions_doctrine["Field Fortifications"]
  grand_assault_doctrine["Coordinated Assault"]
  mechanized_offensive_doctrine["Mechanised Forces"]
  hold_the_line["Prepared Defence"]
  assault_concentration_doctrine["Concentrated Assault"]
  concentration_of_firepower["Anti-Armour Tactics"]
  old_world_tactics["Motorised Deployment"]
  grunt_level_radio_integration_doctrine_tech["Soldier Level Radio Integration"]
  old_world_thunder["Armoured Assault"]
  hail_of_lead_doctrine_tech["Suppressive Firepower"]
  old_world_lightning["Rapid Motorised Deployment"]
  forward_fire_base_doctrine_tech["Forward Fire-Base"]
  mechanized_onslaught["Coordinated Onslaught"]
  rapid_weapon_redeployment_doctrine_tech["Rapid Redeployment"]
  grand_army --> grand_battle_plan_owb
  grand_battle_plan_owb --> fortified_positions_doctrine
  fortified_positions_doctrine --> grand_assault_doctrine
  grand_assault_doctrine --> mechanized_offensive_doctrine
  grand_assault_doctrine --> hold_the_line
  mechanized_offensive_doctrine --> assault_concentration_doctrine
  hold_the_line --> concentration_of_firepower
  assault_concentration_doctrine --> old_world_tactics
  concentration_of_firepower --> grunt_level_radio_integration_doctrine_tech
  old_world_tactics --> old_world_thunder
  grunt_level_radio_integration_doctrine_tech --> hail_of_lead_doctrine_tech
  old_world_thunder --> old_world_lightning
  hail_of_lead_doctrine_tech --> forward_fire_base_doctrine_tech
  old_world_lightning --> mechanized_onslaught
  forward_fire_base_doctrine_tech --> rapid_weapon_redeployment_doctrine_tech
  hold_the_line -.- mechanized_offensive_doctrine
```

## Asymmetric Warfare

We can't hope to match our enemies industrial might or their understanding of technology - but we need neither. Terror tactics, guerrilla warfare, and mass assaults will win the day.

| Branch caption | Hover text |
| --- | --- |
| Ancient Tactics | Studying the tactics of great empires before ours, and putting them into practice, will make us succeed where they failed. |
| Wasteland Tactics | We can learn from the deadly creatures of the wasteland, using their ferocity and feral tactics will make us truly terrifying opponents. |

| Left | Centre | Right |
| --- | --- | --- |
|  | **Asymmetric Warfare**<br>To win we must be unpredictable. Our men are many and our industry is few, but this does not hinder us. If we want to dominate the wasteland we must put technology behind us. Lasers will not win the day: our numbers will. |  |
|  | **Foraging**<br>Broc flower, barrel cactus fruit, mutfruit... the list goes on. The wasteland offers many fruits, berries, and leaves for our men to harvest. Scouts are expected to forage for food while ahead of the army, leading to greater chances of survival when cut off from the main force. |  |
|  | **Improvised Obstructions**<br>Spiked barricades can be quickly and easily constructed before or during engagements, and set up to deter enemy formations from large assaults. While creating these barricades we will inevitably end up with leftover spikes, which our soldiers can modify into makeshift javelins. |  |
| **Decimation**<br>Failure must be punished, but how can an army punish large groups of offenders? Decimation is the answer. Divide the men into groups of ten and force them to draw lots. Whichever man the lot falls to is executed by his nine peers for the failure of the whole. |  | **Wasteland Knowledge**<br>Growing up under the unforgiving sun of the dead land makes our soldiers more keenly aware of their surroundings. The innate ability to recognise a safe place to rest, to know which paths to take, and to be able to traverse the wastes at great speed: we possess all of these qualities. |
| **Wedge Formations**<br>We can thin our lines and concentrate men in the middle, like a wedge, to smash through enemy lines. This tactic was used extensively by the ancient Roman Empire to great effect, and we can similarly put it to good use in the wasteland. |  | **Wasteland Intuition**<br>Split second decision making is often the difference between life and death. For our soldiers who've grown up in the harsh sands of the wasteland, relying on intuition is second nature to them. Instinctively knowing when an enemy is approaching, or where to look for danger, gives us an edge on the battlefield. |
| **Cannae Formations**<br>Building off of our use of the wedge formation, we can also train our troops to utilise the Cannae tactic. Strong outer formations with a weak centre left deliberately open to encourage the enemy to pile in and become enveloped. |  | **The Gang**<br>If you're fighting alone you're dying alone. Everyone in the wasteland knows, from raiders to dirt licking tribals, that you need buddies to stay alive. Someone to watch your back, a gang of pals to help you clean out a place and polish off the loot. Sure it can get annoying being bossed around—but it's better than being dead. |
| **Cult of Personality**<br>Our might draws many wastelanders to our ranks: like moths to the flame. Our rule is harsh but fair, and our brutality protects settlers from the horrors of the wasteland. If an enemy ever marches through our lands they will find themselves constantly harassed by our population. |  | **Animal Observation**<br>Nature is scary. Wasteland creatures can kill a man faster than most weapons can, and they'll move onto the next guy faster than you can reload, too. We can learn from the deadly predators of the wasteland to make our armies much deadlier. |
| **Strong Right Flank**<br>Much like the wedge and Cannae formations, the strong right flank is a tactic designed to overwhelm the enemy. Concentrating our forces on the right flank allows them to break the enemy's left flank, then they "roll up the line" and attack the enemy from the rear. |  | **Nightstalker Tactics**<br>Capable of turning themselves invisible when they feel threatened, Nightstalkers are experts of stealth. Although we obviously can't turn invisible we can learn a lot from the way they stalk their prey, as well as their tendency to fight in quick strikes rather than prolonged engagements. |
| **Military Engineering**<br>Roman Legions constructed their own fortifications on the move. Their camps were more akin to permanent settlements, fit with walls, trenches, watch towers, and so on. By adopting these methods our armies will be much harder to remove from occupied territory. |  | **Cazadore Venom**<br>Simple poisons aren't good enough any more. If we truly want to harm our enemies inside and out from the first engagement, radscorpion poison won't do. Our men must hunt the fearsome cazadores, harvest their venom, and return to us. If nothing else the experience will teach them the importance of a speedy retreat. |
| **The Legion**<br>The Roman Legion was the pinnacle of military tactics in the ancient era. Legionaries were capable of reorganising their formation at a moments notice, with their commanders shouting orders in the middle of battle, instructing them to become one of many formations. We will become a true Legion: and nobody will be able to stop us. |  | **Deathclaw Ferocity**<br>Feared throughout the continent for their ability to murder anything within seconds, the mighty deathclaw is the apex predator of the wasteland. Where did they come from? Nobody knows, but wherever deathclaws go death follows. We must become like them, a terrifying power that all living men fear. |

```mermaid
flowchart TD
  terror_tactics["Asymmetric Warfare"]
  pocket_defence_doctrine["Foraging"]
  terror_tactics_actual["Improvised Obstructions"]
  decimato_doctrine["Decimation"]
  tribal_wisdom_doctrine["Wasteland Knowledge"]
  ego_gloriam_nominis["Wedge Formations"]
  the_dog_barks["Wasteland Intuition"]
  prae_timore_mortis["Cannae Formations"]
  the_wolf_pack["The Gang"]
  exitum["Cult of Personality"]
  the_mirelurk_pincer["Animal Observation"]
  invisibilia_mortem["Strong Right Flank"]
  the_nightstalkers_bite["Nightstalker Tactics"]
  divide_et_vincet["Military Engineering"]
  the_cazadores_speed["Cazadore Venom"]
  summa_bellum["The Legion"]
  the_deathclaws_might["Deathclaw Ferocity"]
  terror_tactics --> pocket_defence_doctrine
  pocket_defence_doctrine --> terror_tactics_actual
  terror_tactics_actual --> decimato_doctrine
  terror_tactics_actual --> tribal_wisdom_doctrine
  decimato_doctrine --> ego_gloriam_nominis
  tribal_wisdom_doctrine --> the_dog_barks
  ego_gloriam_nominis --> prae_timore_mortis
  the_dog_barks --> the_wolf_pack
  prae_timore_mortis --> exitum
  the_wolf_pack --> the_mirelurk_pincer
  exitum --> invisibilia_mortem
  the_mirelurk_pincer --> the_nightstalkers_bite
  invisibilia_mortem --> divide_et_vincet
  the_nightstalkers_bite --> the_cazadores_speed
  divide_et_vincet --> summa_bellum
  the_cazadores_speed --> the_deathclaws_might
  decimato_doctrine -.- tribal_wisdom_doctrine
```

## Outsider Warfare

Outcast from society, forced to forge their own fate. But also free from any and all restraint.

| Left | Centre | Right |
| --- | --- | --- |
|  | **Outsider-Inspired Warfare**<br>Our people have not only survived, but even thrived, in this accursed hellscape. Now, we fight for the very supremacy of our species. It’s time for us to fully become ‘monsters’ and strike fear into the hearts of those who would dare prey upon us. |  |
|  | **Mutated Endurance**<br>Our bodies have become nearly impervious to radiation and other mutagenic agents after generations of being exposed to them. This unique genetic advantage is perfect for our military, as we will be able to rally our units more quickly and secure enemy territory without our soldiers needing to frequently rest, recuperate, or heal. |  |
|  | **Mutated Strength Mastery**<br>After centuries of living in the wasteland, we have developed muscle mass and bone structure that far exceeds those of regular humans. It is vital that our forces utilize this superior strength as it will help to simplify logistics, remove obstructions, and smash through enemy lines. |  |
| **Early Training Regimen**<br>The adage ‘practice makes perfect’ still applies to our kind. Our forces must begin physical training as soon as they are inducted, to allow our soldiers to endure more punishment. While this may cause our units to not be as cohesive as desired, this will be eclipsed by our soldiers towering victoriously over our enemies’ corpses. |  | **Early Tactical Lessons**<br>While an attacking squad of heavily-armed mutants can strike fear into enemies, an unorganised one won’t. It is vital that we instruct unit formations, basic infantry maneuvers, and unit assault tactics at the onset of their training so that in the face of adversity, unit cohesion is ultimately preserved. |
| **Adapted Armour Doctrine**<br>Similar to how the humans don pre-War and indigenous armour, so too can we craft our own. The innumerable vehicular husks around the wastes provide an excellent and almost inexhaustible source of armour. It may slow our soldiers down, but the added protection is more than worth any sacrifice in speed. |  | **Light Infantry Doctrine**<br>Years of running from enormous predators and murderous humans have greatly improved our ability to cover land. Now, as a combined force, we present a rapidly approaching threat. The growing thunder of our forces marching, striking with the speed of lightning itself, shall instill fear amongst the enemy’s ranks. |
| **Inherent Tactical Knowledge**<br>Since the dawn of war, certain truths have held constant; there is strength in superior numbers, a good defense is a good offense, and that it is beneficial to help ones’ allies when they are in trouble. It is absolutely vital that we incorporate basic battlefield tactics into our standard training regimens. |  | **Enhanced Perception Training**<br>Our transformations have not only enhanced our physical strength, but many of our senses as well. These natural advantages are perfectly suited for reconnaissance and intel gathering. We will teach our soldiers how to fully utilise our abilities to secure intelligence and, ultimately, superiority over the battlespace. |
|  | **Battlefield Scavenging**<br>No matter our logistical capacity, frontline units will most likely be undersupplied. The answer to this problem lies in living off of the wasteland. With basic survival training and utilising the tools given to us, we can scavenge weapons and procure provisions from environments that can be easily accessed. |  |
|  | **Selective Exposure**<br>Mutation affects everyone differently. Because of this, there is a difference in overall strength between the weakest and strongest in our rank and file. It has been proposed that we subject only our strongest to radiation and other mutating agents. In doing so, our best soldiers will push their capabilities even further beyond. |  |
| **Lessons of the Past**<br>War never changes, but the methods by which it is waged have. Countless decades of fighting across the wasteland have bestowed upon us invaluable lessons and tactics. Incorporating this knowledge into our drilling and training maneuvers will help us avoid making the mistakes of the past, while paving the way for new tactics. |  | **Veteran Integration**<br>Word of us has spread around the wasteland, and veterans of mutant armies have come offering their service and expertise. Incorporating them will not only raise morale, but their mastery of the wasteland and extensive knowledge in fighting humans will make us that much more of an effective fighting force. |
|  | **Strategic Training Regimen**<br>Our military will only be as effective as the commands its leaders issue. Our unit and army leaders must now learn how to make split second decisions for large groups. Instructing them on how to administer our warfighting doctrines will teach them how to effectively organize and lead our forces. |  |
| **Accurate Radiation Exposure**<br>Raw exposure to radiation has allowed us to drastically improve our strength and physique. However, this is not very efficient. By administering targeted doses of radiation to our soldiers, they will receive all of the benefits of radiation-induced mutations, while receiving minimal negative side effects. |  | **Efficient Exposure Methods**<br>Our military must constantly be sustained, and recruiting existing mutants cannot keep up with that demand. A more effective method is subjecting both recruits and soldiers to concentrated amounts of mutagens. This will provide us a wider selection of manpower and enhance the offensive capabilities of our soldiers. |

```mermaid
flowchart TD
  outsider_warfare_doctrine["Outsider-Inspired Warfare"]
  we_are_different_doctrine["Mutated Endurance"]
  we_are_special_doctrine["Mutated Strength Mastery"]
  we_are_strong_doctrine["Early Training Regimen"]
  we_are_smart_doctrine["Early Tactical Lessons"]
  we_are_enduring_doctrine["Adapted Armour Doctrine"]
  we_are_fast_doctrine["Light Infantry Doctrine"]
  we_are_beautiful_doctrine["Inherent Tactical Knowledge"]
  we_are_perceptive_doctrine["Enhanced Perception Training"]
  we_are_fortunate_doctrine["Battlefield Scavenging"]
  the_chosen_ones_doctrine["Selective Exposure"]
  the_master_servant_doctrine["Lessons of the Past"]
  ageless_experience_doctrine["Veteran Integration"]
  army_of_outsiders_doctrine["Strategic Training Regimen"]
  master_race_doctrine["Accurate Radiation Exposure"]
  mixed_army_doctrine["Efficient Exposure Methods"]
  outsider_warfare_doctrine --> we_are_different_doctrine
  we_are_different_doctrine --> we_are_special_doctrine
  we_are_special_doctrine --> we_are_strong_doctrine
  we_are_special_doctrine --> we_are_smart_doctrine
  we_are_strong_doctrine --> we_are_enduring_doctrine
  we_are_strong_doctrine --> we_are_fast_doctrine
  we_are_smart_doctrine --> we_are_enduring_doctrine
  we_are_smart_doctrine --> we_are_fast_doctrine
  we_are_enduring_doctrine --> we_are_beautiful_doctrine
  we_are_enduring_doctrine --> we_are_perceptive_doctrine
  we_are_fast_doctrine --> we_are_beautiful_doctrine
  we_are_fast_doctrine --> we_are_perceptive_doctrine
  we_are_beautiful_doctrine --> we_are_fortunate_doctrine
  we_are_perceptive_doctrine --> we_are_fortunate_doctrine
  we_are_fortunate_doctrine --> the_chosen_ones_doctrine
  the_chosen_ones_doctrine --> army_of_outsiders_doctrine
  the_chosen_ones_doctrine --> the_master_servant_doctrine
  the_chosen_ones_doctrine --> ageless_experience_doctrine
  army_of_outsiders_doctrine --> master_race_doctrine
  army_of_outsiders_doctrine --> mixed_army_doctrine
  ageless_experience_doctrine -.- the_master_servant_doctrine
  master_race_doctrine -.- mixed_army_doctrine
  we_are_beautiful_doctrine -.- we_are_perceptive_doctrine
  we_are_enduring_doctrine -.- we_are_fast_doctrine
  we_are_smart_doctrine -.- we_are_strong_doctrine
```

## Installed sources

- [Doctrine definitions](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/common/technologies/tech_fallout_land_doctrine.txt>)
- [Screen layout](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/interface/countrytechtreeview.gui>)
- [English wording](<E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline/localisation/english/Technology_and_Equipment/technology_doctrines_l_english.yml>)
