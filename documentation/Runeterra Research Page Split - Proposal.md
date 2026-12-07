# Runeterra research page split

Implementation record, 2 December 2026. All ten requested pages are registered and laid out in two rows of research tabs. Ranged Arms has three research and equipment lines. Mythic Arms & Relics tracks Frostguard access and a one-time True Ice issue. Earned Powers records campaign awards. Air Combat has Skycruisers, six focus-earned drakes, Swiftwing flying cavalry and ground defence. Native rendering and production remain open.

## The page map

| Page | Research families and initial material | Visual promise | Access rule |
| --- | --- | --- | --- |
| **Army Methods** | Elite Units, Grand Army, Irregular, Warband, Mobile, Stronghold, Siege, Expeditionary and Integrated Host; Elite Guard and operational schools. Engineered Warfare and Void Swarm remain army roots. Arcane Cadres leaves this page. | Commanders and formations choosing how to fight, with no region's equipment assumed. | Generic roots open to all; rare roots check their force capability. Army-root XOR remains global. |
| **Arcane Magic** | The former Arcane Cadres research IDs become an independent magic doctrine track. Add Ixtali elemental axioms, organized battle-mages, wards and spiritual practices in separate lanes. A taught Ixtali axiom is distinct from merely living in Ixtal. | Structured spellcraft applied beside troops; individual traditions have their own labeled lanes. | Any matching magic tradition/route flag reveals its lane. Arcane Magic can coexist with an army method, but one tradition does not grant all magic. |
| **Chemical Arts** | Chemtech, Shimmer, delivery methods, protective equipment and later Zaunite branches. The existing Chemical Warfare and Shimmer pairs are the first candidates to move. | Laboratories, field dosing and contamination control; assault power has upkeep and exposure costs. | Chemtech and Shimmer each use separate flags, even within Zaun. |
| **Hextech** | Hextech Deployment and Precision first; Hexcore-specific technology is a later lane with its own gate. | Crystal-powered field devices, workshop capacity and careful deployment. | `rt_doctrine_show_hextech` grants the page/lane; Hexcore needs its separate selector. |
| **Robotics and Constructs** | The current Robotic Support pair first. Later machine units require an equipment, battalion, production and AI path; a robot icon alone does not grant one. | Assembly, maintenance and controlled field use. | `rt_doctrine_show_robotics` or an authored acquisition route. Do not equate every magical construct with Piltover robotics. |
| **Ranged Arms** | Rocks and slings, bows, crossbows, gunpowder, field artillery and anti-air. Reuse the existing artillery folder where practical and move compatible infantry projectile branches by stable ID. | Parallel weapon families, range and ammunition differences, rather than a universal gun upgrade. | Common early arms open broadly; manufacturing and advanced ammunition need their own gates. |
| **Beasts and Creatures** | Mount training, cavalry, trained beasts and controlled creatures. The current three Mounted Maneuvers nodes are the first movable lane. Void hybridization is a restricted creature-integration lane, not a generic animal upgrade. | The relationship among handler, creature, training and supply. | Possession of a beast is not enough; a viable breeding, taming, alliance or recruitment route grants the specific lane. |
| **Mythic Arms and Relics** | True Ice weapons, Darkin arms, Void weapons/artifacts, spirit or elemental weapons, and other named relic classes. Separate recovery, attunement and rare fabrication. | The bearer and the artifact's cost or limitation, not rows of mass-produced legendary weapons. | Route, wielder and material flags per tradition. Finding a relic does not grant the means to reproduce it. |
| **Earned Powers** | Focus, event, decision and project rewards: unique traits, military powers and exceptional unlocks. A visible record of what has been earned, with source and owner. | A hall of earned capabilities, each tied to its source. | Awards cannot be researched for ordinary science points. Keep character traits in character data; the page displays the grant and its actual effect. A custom read-only panel may be needed. |
| **Air Combat** | Dragons, trained flying creatures, airships, small craft and later upgrades; air defense and ground warning remain accessible without a flying force. | Scarce access to the sky, with separate living and engineered flight lanes. | First prove acquisition, then production/recruitment, then an operational wing. No country receives flight merely because the vanilla air tree exists. |

**Author decision, 2 December 2026:** remove Arcane Cadres as an army method. Reuse its 14 existing technology IDs as the independent **Arcane Magic** track, preserving researched saves. The page title is a broad player-facing label for magic and arcane powers, not a claim that Ixtali, spirit, celestial and other traditions are one school. Engineered Warfare and Void Swarm stay among the mutually exclusive army methods. The land page consequently has eleven army roots, while Arcane Magic can coexist with one of them. The 27 specialization nodes split into Army Methods (Elite Guard and operational schools), Chemical Arts (chemtech and Shimmer), Hextech, Robotics, and Beasts (mounted training and restricted Void hybridization). Their current effects stay fixed until a balance pass.

## Active wallpaper sources

| Page | Existing Runeterra/League art used | What it should communicate |
| --- | --- | --- |
| Arcane Magic | `Ixtal/Ixtal_The_Axiomata_02.jpg` | Taught spellcraft and field workings; the picture does not define every magic tradition. |
| Chemical Arts | `Champions/Singed/LeagueofLegends_ArcaneSeason2Skins_ShimmerLabSinged_SplashArt-1024x576.jpg` | A Zaunite chemist, dosing apparatus and hazardous supply. |
| Hextech | `Zaun x Piltover/Piltover_Workshops.webp` | Crystal-powered workshop production before field deployment. |
| Robotics | `Zaun x Piltover/Piltover_Workshop_Of_The_Horological_Institute.webp` | Design, assembly and maintenance of machines. |
| Beasts & Creatures | `Noxus/Noxus_Basilisks.webp` | Handlers and mounted creatures; Void hybridization remains a separate restricted lane. |
| Air Combat | [Riot Ferros Skycruiser card art](https://dd.b.pvp.net/latest/set5/en_us/img/cards/05PZ028-full.png) | An earned route into the sky, with Piltovan airships visible behind the research lanes. |

These are real archived images, tinted for node legibility. The tab glyphs come from League ability art or the Ferros card crop. The DDS textures and GFX bindings are generated by `tools/split_rt_arcane_magic_page.py`, `tools/build_rt_capability_pages.py` and `tools/build_rt_air_combat_page.py`. The active art has been inspected as standalone wallpapers; native layout is still unverified.

## Air access is a separate campaign contract

**Author decision, 2 December 2026:** Piltover alone begins the 990 scenario with airship knowledge and the means to produce one. It does **not** begin with an operational airship wing. Other countries need a named later route for flight. Riot's [Legends of Runeterra Ferros Skycruiser card art](https://dd.b.pvp.net/latest/set5/en_us/img/cards/05PZ028-full.png) depicts Piltovan airships; Piltover's specific 990 start is a campaign adaptation, not a dated canon claim.

The current startup effect records `rt_airship_knowledge` and `rt_airship_production_access` for original-tag PLT only and grants `rt_airship_design`. The technology unlocks the `rt_airship_transport_1` equipment model, while the archetype checks the production flag. No air wing, stockpile or production line is granted by this effect. Inherited air research is now locally gated in both classic and BBA files, and the startup effect clears the generic early fighter grants. Static structure is checked; native production, load order and both DLC paths are still unverified.

Local country histories currently contain `early_fighter` and `cv_early_fighter` grants for **25** Azir countries, including GES, GWS, JGL and VOI. The Quarior/Runeterra dependencies have further histories. The new-game startup effect cancels those two grants. The classic `air_techs_folder` and By Blood Alone `bba_air_techs_folder` are separate paths; local copies of their 42 and 43 Quarior tech definitions require `rt_general_aircraft_access`. A later named focus can pass that flag. This is not yet a native guarantee that no inherited stockpile, production line or wing exists.

For every air-capable route record three independent states: **knowledge** (can research/design), **means** (can make or recruit the unit), and **deployment** (has a wing and infrastructure). A single dragon champion may be a land unit or event effect without becoming a reproducible air wing. [Shyvana's official profile](https://universe.leagueoflegends.com/en_US/champion/shyvana/) establishes her own flight and Demacian service, not a national dragon fleet. [Demacia's regional art](https://universe.leagueoflegends.com/en_GB/region/demacia/?mv=image-gallery-1) shows raptor knights, which is a candidate for a specific mounted/flying route after the 990 roster is checked. [Ixtal's regional account](https://universe.leagueoflegends.com/en_GB/region/ixtal/?mv=image-gallery-2) places elemental drakes in abandoned ruins; their presence alone does not establish Ixtali military control. [Corki's official profile](https://universe.leagueoflegends.com/en_US/champion/corki/) supports an engineered flight lane around a particular pilot and defense force. The Ferros card art shows Piltovan skycruisers, but their exact 990 availability remains the author's campaign choice.

The Air Combat page stays visible to everyone; Skycruiser and drake branches require their own flags. Two public ground warning/anti-air technologies remain available to non-fliers. The new-game startup effect removes the two generic fighter technologies centrally while preserving country-history files and save-stable IDs. Check inherited equipment stock, production, air wings, AI and saves in native play before calling this scarcity rule complete.

## Migration and verification order

### Ranged, relic and earned-power boundary

The existing infantry technologies continue to issue common local weapons and kit to line forces. Artillery and anti-air keep their inherited production paths. Ranged Arms adds three distinct divisional support options:

| Research | Access | Equipment burden | Equipment role |
| --- | --- | --- | --- |
| Sling Drills | Shared | 30 kits at 0.30 IC each, supply 0.025 | 2.4 soft attack, 1.5 defence, 90% reliability |
| Bow Workshops | Shared | 36 kits at 0.60 IC each, supply 0.040 | 4 soft attack, 4 defence, 80% reliability |
| Powder Armories | BLG, PLT, ZAU or an explicit `rt_powder_armory_access` grant | 36 kits at 1.25 IC each, 2 iron on the line, supply 0.075 | 6 soft attack, 0.6 hard attack, 3 defence, 1.2 breakthrough, 72% reliability |

Research unlocks both the company and its matching equipment. These values are the script inputs before battalion, division and doctrine modifiers. Freljord's existing True Ice harvest and reinforcement routes feed Mythic Arms & Relics. An active Frostguard harvest also allows **Equip the Iceborn Retainers** once. It costs 45 PP and 10 seal integrity and issues 24 armaments, enough to equip one support company at full strength. Each armament has 8 soft attack, 3 hard attack, 4 defence, 2.5 breakthrough, 11 piercing and 92% reliability. Their equipment is unavailable to factory lines. The presence of True Ice armaments is an adaptation based on the Frostguard's use of the material in [Riot's The Eye in the Abyss](https://universe.leagueoflegends.com/en_US/story/the-eye-in-the-abyss/).

Earned Powers reads existing campaign state for the Ascended Council, Rupture Wardens, Hexore nationalization, Ixtali engineering, drake pacts, engineered trials, Empowered King, and Swiftwing Flight. The records grant no effects. Darkin, Void and other enchanted relic records describe the acquisition requirements for future authored rewards.

1. **Inventory:** list every current tech ID, folder, prerequisite, country start, equipment unlock, stockpile, production line, AI preference and focus/decision grant across Azir, Runeterra and Quarior. Mark present, inherited and missing content separately. The existing `documentation/technology-990/Current technology nodes.csv` and country evidence CSV are starting indexes.
2. **Choose access:** resolve the 990 starting air roster. Arcane Magic is now an independent track; Engineered Warfare and Void Swarm stay as army roots. For each page, name a capability flag and the focus, decision, event, tag or researched prerequisite that sets it. A country tag may select page visibility; research still grants the actual bonus.
3. **Build pages:** all ten have folder registrations, GUI containers, tabs and English text. The three Armory and Record pages use the common research background. Native tab rendering and dynamic updates remain to test.
4. **Move research — complete for the existing nodes:** the existing chemical, Hextech, robotics, mounted and magic IDs retain their effects and prerequisites in their new folders. Give empty future lanes a documented design entry rather than a clickable placeholder technology. Handle the earned-powers page as a read-only UI/grant system.
5. **Replace air content:** the classic and BBA Quarior air files require an aircraft-access flag. Piltover has Skycruisers, all six drake models have named focus callers, and Silverwing Bonding opens Swiftwing Flight. Native checks cover load order, equipment, AI production, save behavior and deployment in both DLC modes.
6. **Prove it:** static checks for folder registration, sprites, localization, gates, stable IDs and equipment callers; then user-run native checks of page layout, research, late unlock, AI, production, save/reload and two-player synchronization. Test with and without BBA, AAT and other relevant DLC.

## Open author decisions

- **Air at the 990 start — resolved 2 December 2026:** PLT alone has initial airship knowledge and production; no starting wing. Later dragon, air creature or flying-machine access must be named by its own route.
- **Arcane access:** the shared root now requires `rt_magic_practice_access`; the initial selector list follows the existing ION/XER/MRE/ICA/IXT Arcane AI list. These flags are separate: AI preference does not grant magical capability. Audit each starting country and add finer tradition selectors before claiming the full magic page is complete.

Record Arcane tradition access before assigning starting magical capabilities. The Arcane layout, save-stable IDs and air opening above are approved; exact equipment strengths and later flight routes still need source review.
