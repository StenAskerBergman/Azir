"""Write documentation/Runeterra Resources Table.xlsx from runeterra_resource_states.py output.

Usage: python -B tools/runeterra_resource_table.py <states.json> "documentation/Runeterra Resources Table.xlsx"
"""
import json
import sys
from collections import Counter, defaultdict

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

states = json.load(open(sys.argv[1]))
OUT = sys.argv[2]

SHARED = ["Iron", "Timber", "Coal and Powder", "Chemtech", "Arcane Reagents", "Advanced Components"]

RESOURCES = [
    # key, name, kind, realm, what it is, why not too powerful, gear use, phase, source
    ("steel", "Iron", "Shared (vanilla renamed)", "All", "Ore, iron and bronze", "Common metal", "Every army's base metal", 1, "-"),
    ("rubber", "Timber", "Shared (vanilla renamed)", "All", "Hardwoods, shipwood, bowstaves", "Common", "Hafts, bows, ships, carts", 1, "-"),
    ("coal", "Coal and Powder", "Shared (vanilla renamed)", "All", "Furnace coal and black powder", "Common", "Forges and firearms", 1, "-"),
    ("oil", "Chemtech", "Shared (vanilla renamed)", "All", "Chemical fuel and alchemical feedstock", "Industrial, not magic", "Fuel; Zaun's raw material for Shimmer", 1, "-"),
    ("aluminium", "Arcane Reagents", "Shared (vanilla renamed)", "All", "Herbs, inks, charged dusts", "Ordinary magic materials", "Enchanted and alchemical gear", 1, "-"),
    ("advanced_components", "Advanced Components", "Shared (new, from OWB)", "All", "Precision parts, springs, lenses, gearing", "Manufactured, not magic", "Final tier for everyone; made in industrial hubs", 1, "OWB 'advanced'"),
    ("tungsten", "Petricite", "Regional (repurposed key)", "Demacia (DEM, MRE)", "Petricite-grove wood mixed with ash and lime", "Dampens magic; grants none", "Armour and anti-mage gear", 1, "wiki Universe:Petricite"),
    ("chromium", "Hexite Crystals", "Regional (repurposed key)", "Piltover (PLT); mined at the Crystal Scar (CRY)", "Volatile blue crystal that powers hextech (current canon)", "Refined crystal; the Hexcore is a project, not a resource", "Hextech gear; Hexcore tier costs extra", 1, "wiki Universe:Hextech; Crystal Scar"),
    ("azirite", "Azirite (blood glass)", "Regional (new)", "Shurima (SHU, NAZ, NAS, GWS, GES, GSD; nomads at low tiers) and Xerath (XER)", "Red, sharp glass from Tereshni's foundries (state 101); smaller deposit at Nerimazeth (139)", "Glasswork craft good", "Shurima blades and Ascended arms; Xerath arcane constructs", 1, "wiki Universe:Tereshni"),
    ("whipwillow", "Whipwillow (living wood)", "Regional (new)", "Ionian provinces (ION, BHL, SXN, HJO, ZHY; NIO when Ionian)", "Living wood shaped by woodweavers", "Shaped wood, not a spirit", "Shared Ionian line; pooled by the Compact", 1, "wiki Universe:Ionia"),
    ("shimmer", "Shimmer", "Regional (new, manufactured)", "Zaun / Undercity (ZAU)", "Corrosive chemtech by-product", "Dangerous; costs its maker stability", "Shimmer tier gear; made from Chemtech", 1, "Fandom / wiki Piltover"),
    ("tusk_and_hide", "Tusk and Hide", "Regional (new)", "Freljord tribes (AVA, WIN, URS, FRO)", "Elnük, drüvask and mammoth bone, wool and hide", "Animal products", "All tribal gear, in different measure", 2, "wiki Universe:Freljord, Winter's Claw"),
    ("targonite", "Targonite", "Regional (new)", "Targon (TAR)", "Blue stone found only on Mount Targon", "Rare mineral; moonstone rejected", "Rakkor gear; Lunari moonsilver elite tier", 2, "wiki Universe:Targon"),
    ("serpent_oil", "Serpent Oil", "Regional (new)", "Bilgewater (BLG); Aurma optional", "Oil, bone and meat of hunted sea monsters", "Hunted commodity", "Powder, lamps, ship and artillery gear", 2, "fan wiki + Loading Screen tip"),
    ("earthdrawn_metal", "Earthdrawn Metal", "Regional (new)", "Ixtal (IXT)", "Precious metals drawn from the earth by Magma Arcology mages", "Ordinary metal", "Elemental Engineering Company kits", 2, "wiki Universe:Ixtal"),
]

REALMS = [
    # realm, tags, material, mix vs generic Iron-heavy recipe, company, special tier, phase
    ("Ionian provinces", "ION BHL SXN HJO ZHY NIO*", "Whipwillow", "Timber + Arcane Reagents + Whipwillow; Iron at most 1", "Shared provincial workshop: -15% resource need, -10% capacity", "Ionian Compact: +1 Timber and +1 Arcane per other member (cap +6); shared tech group", 1),
    ("Shurima", "SHU NAZ NAS GWS GES GSD", "Azirite", "Iron + Arcane Reagents + Azirite; Timber almost absent", "Sun-forges: steadier efficiency", "SHU only: Ascended arms after the Sun Disc", 1),
    ("Shuriman nomads", "SHK JGL RAI WRL", "Azirite (low tiers)", "Shurima mix at lower cost", "Caravan smiths: -10% production cost", "-", 1),
    ("Piltover", "PLT", "Hexite Crystals", "Iron + Hexite Crystals + Advanced Components", "Hextech licensers: +reliability", "Hexcore (Twin Cities Tier 3)", 1),
    ("Zaun / Undercity", "ZAU", "Shimmer", "Chemtech + Iron + Shimmer; little Timber", "Chem-barons: +capacity, -reliability", "Shimmer (Twin Cities Tier 2-3)", 1),
    ("Demacia", "DEM MRE", "Petricite", "Iron + Petricite", "Royal armouries", "Petricite anti-mage line", 1),
    ("Xerath's Arcane Order", "XER", "Azirite (contested with Shurima)", "Arcane Reagents + Azirite; almost no Iron or Timber", "-", "Arcane constructs", 2),
    ("Ixtal", "IXT", "Earthdrawn Metal", "Timber + Arcane Reagents + Earthdrawn Metal; never Chemtech", "Elemental Engineering Company (decided 26 Nov)", "Inside the IXT signature packet", 2),
    ("Avarosa", "AVA", "Tusk and Hide", "Balanced Iron + Tusk and Hide", "Hearth smiths: +efficiency", "-", 2),
    ("Winter's Claw", "WIN", "Tusk and Hide", "Heavy Tusk and Hide, light Iron", "Raid salvage: -15% cost, -reliability", "-", 2),
    ("Ursine", "URS", "Tusk and Hide", "Most Tusk and Hide, least Iron", "-", "Beast lines", 2),
    ("Frostguard", "FRO", "Tusk and Hide", "Freljord base", "Fortress quarries: fortification and artillery", "No True Ice", 2),
    ("Targon", "TAR", "Targonite", "Iron + Targonite + Timber (lowlands)", "Rakkor armourers", "Lunari moonsilver elite (extra Targonite)", 2),
    ("Bilgewater", "BLG", "Serpent Oil", "Iron + Timber + Coal and Powder + Serpent Oil", "Salvage yards: -10% cost", "Powder-heavy artillery and demolitions", 2),
    ("Aurma", "AUR", "Serpent Oil or Aurman leather", "Bilgewater maritime mix", "Shared with Bilgewater", "Needs author OK: AUR closed", 3),
]
GROUP = {}
for realm, tags, material, *_ in REALMS:
    for tag in tags.replace("*", "").split():
        GROUP[tag] = material

# Climate model: weather thresholds are applied in this order; weights 0-3 for each shared resource.
CLIMATES = [
    ("Polar / tundra", "mean temp <= 0 C or snow+blizzard >= 0.30",
     "Siberia, Arctic Canada, Greenland, Svalbard, Lapland",
     "Furs and hides; walrus and mammoth ivory (Siberian ivory trade); whale and seal oil; fish; reindeer; iron and nickel (Norilsk); coal (Svalbard); diamonds (Yakutia); gold (Klondike, Kolyma)",
     {"Iron": 3, "Timber": 1, "Coal and Powder": 2, "Chemtech": 1, "Arcane Reagents": 0, "Advanced Components": 0},
     "Tusk and Hide", "Seal and whale oil count as Chemtech-grade fuel at low output. Little manufacturing."),
    ("Boreal / cold", "mean temp < 8 C or snow+blizzard >= 0.12",
     "Scandinavia, Finland, Russian taiga, Canadian Shield",
     "Conifer timber, furs, iron ore (Kiruna), copper, peat, coal, fish",
     {"Iron": 2, "Timber": 3, "Coal and Powder": 2, "Chemtech": 0, "Arcane Reagents": 1, "Advanced Components": 0},
     "Tusk and Hide (fringe)", "No current state is classed boreal; kept for map edits."),
    ("Hot arid", "sandstorm >= 0.05, or rain < 0.15 and mean temp >= 18 C",
     "Sahara, Arabia, Atacama, Mesopotamia, Egypt",
     "Crude oil and gas (Persian Gulf); copper (Timna, Atacama); gold (Nubia); salt and natron; silica sand for glass (Egyptian and Phoenician glassmaking); nitrates/saltpetre for gunpowder (Atacama); phosphate; gypsum; lithium (salt flats)",
     {"Iron": 2, "Timber": 0, "Coal and Powder": 2, "Chemtech": 3, "Arcane Reagents": 2, "Advanced Components": 0},
     "Azirite", "Desert glassmaking on Earth is the direct analogue for Azirite. Nitrates give powder without coal."),
    ("Tropical humid", "mean temp >= 22 C and rain >= 0.30",
     "Amazon, Congo, Southeast Asia, Caribbean",
     "Hardwoods (teak, mahogany); natural rubber; palm oil; spices, cacao; medicinal plants (quinine); bauxite from laterite soil; tin (Malaya); gold and gemstones; guano and saltpetre on islands; fish, pearls",
     {"Iron": 1, "Timber": 3, "Coal and Powder": 1, "Chemtech": 1, "Arcane Reagents": 3, "Advanced Components": 0},
     "Earthdrawn Metal, Serpent Oil", "Laterite metals suit Ixtal's earth-drawn metal; tropical seas and guano islands suit Bilgewater's serpent oil and powder."),
    ("Warm temperate", "mean temp >= 18 C (not arid or tropical)",
     "Mediterranean, California, central Chile",
     "Olive oil, wine; marble; salt; sulphur (Sicily) for powder; mercury (Almaden); copper (Cyprus); silver; cork",
     {"Iron": 2, "Timber": 1, "Coal and Powder": 2, "Chemtech": 1, "Arcane Reagents": 2, "Advanced Components": 1},
     "-", "Only the Shadow Isles are classed here; their output is a separate design (Black Mist)."),
    ("Cool temperate", "everything else",
     "Western and central Europe, New England, Japan and Korea, the Alps' foothills",
     "Iron ore and coal (Ruhr, Wales, Lorraine); oak timber; limestone and lime; tin and copper (Cornwall); salt; clay; grain and wool",
     {"Iron": 3, "Timber": 2, "Coal and Powder": 3, "Chemtech": 1, "Arcane Reagents": 1, "Advanced Components": 1},
     "Petricite, Whipwillow, Targonite, Hexite Crystals, Shimmer", "Lime and forest is exactly petricite's recipe; Japan-like forested islands suit Ionia's whipwillow."),
]
CLIMATE_W = {c[0]: c[4] for c in CLIMATES}

TERRAIN = [
    ("plains", "Grain, horses, cattle, leather; few minerals", {}, "Farmland: lower total output, no bonus"),
    ("hills", "Ore veins, quarries, pasture, wool", {"Iron": 1, "Coal and Powder": 1}, "Most ore and coal"),
    ("mountain", "Copper, silver, gold (Andes, Potosi); salt mines (Hallstatt); gemstones (Kashmir); stone; yak and llama wool", {"Iron": 1, "Arcane Reagents": 1, "Timber": -1}, "Rare minerals; Targonite's home"),
    ("forest", "Timber, game furs, resin, herbs", {"Timber": 1, "Arcane Reagents": 1}, "Wood and herbs"),
    ("jungle", "Hardwoods, rubber, medicinal plants; poor soil for mining", {"Timber": 1, "Arcane Reagents": 1, "Iron": -1}, "Richest timber and reagents"),
    ("desert", "Oil, nitrates, salt, glass sand", {"Chemtech": 1, "Timber": -1}, "Fuel and powder; no wood"),
    ("marsh", "Peat (fuel), bog iron (medieval Europe's major iron source), reeds, marsh gas", {"Coal and Powder": 1, "Iron": 1, "Chemtech": 1}, "Bog iron and peat"),
    ("urban", "Workshops and factories", {"Advanced Components": 3, "Timber": -1, "Iron": -1}, "Where Advanced Components are made"),
]
TERRAIN_A = {t[0]: t[2] for t in TERRAIN}


def suggest(state):
    weights = dict(CLIMATE_W.get(state["climate"], {}))
    for key, delta in TERRAIN_A.get(state["dominant"], {}).items():
        weights[key] = weights.get(key, 0) + delta
    ranked = [(k, v) for k, v in sorted(weights.items(), key=lambda kv: (-kv[1], SHARED.index(kv[0]))) if v > 0]
    if not ranked:
        return [], []
    top = ranked[0][1]
    primary = [k for k, v in ranked if v == top]  # ties are joint primaries
    return primary, [k for k, v in ranked if v < top][:2]


HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="5B4A2F")
WRAP = Alignment(wrap_text=True, vertical="top")


def sheet(wb, title, header, rows, widths):
    ws = wb.create_sheet(title)
    ws.append(header)
    for row in rows:
        ws.append(list(row))
    for cell in ws[1]:
        cell.font, cell.fill, cell.alignment = HEAD, FILL, Alignment(wrap_text=True, vertical="center")
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = WRAP
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    return ws


wb = Workbook()
wb.remove(wb.active)
sheet(wb, "Resources", ["Key", "Name", "Kind", "Realm", "What it is", "Why it isn't too powerful", "Gear use", "Phase", "Source"],
      RESOURCES, [20, 24, 24, 34, 40, 30, 36, 7, 28])

climate_count = Counter(s["climate"] for s in states)
realm_climate = defaultdict(Counter)
realm_terrain = defaultdict(Counter)
for s in states:
    realm_climate[s["owner"]][s["climate"]] += 1
    realm_terrain[s["owner"]][s["dominant"]] += 1


def realm_mix(tags, counter):
    total = Counter()
    for tag in tags.replace("*", "").split():
        total.update(counter[tag])
    return ", ".join(f"{k} {v}" for k, v in total.most_common())


sheet(wb, "Realms", ["Realm", "Tags", "Climate of its states (990)", "Dominant terrain of its states", "Regional material", "Recipe mix", "Company (MIO)", "Special tier / solution", "Phase"],
      [(r, t, realm_mix(t, realm_climate), realm_mix(t, realm_terrain), m, mix, co, sp, ph) for r, t, m, mix, co, sp, ph in REALMS],
      [22, 22, 30, 30, 22, 40, 34, 40, 7])

realms_in = defaultdict(set)
for realm, tags, *_ in REALMS:
    for tag in tags.replace("*", "").split():
        for c in realm_climate[tag]:
            realms_in[c].add(realm)
sheet(wb, "Climates", ["Climate", "Rule (strategic-region weather averages)", "States", "Realms", "Earth analogues", "What Earth gets there"] + SHARED + ["Regional materials that fit", "Notes"],
      [(c, rule, climate_count.get(c, 0), ", ".join(sorted(realms_in[c])), ana, earth, *[w[k] for k in SHARED], fit, note) for c, rule, ana, earth, w, fit, note in CLIMATES],
      [18, 30, 8, 30, 30, 60, 7, 7, 9, 9, 9, 11, 30, 40])

terrain_count = Counter(s["dominant"] for s in states)
sheet(wb, "Terrain", ["Terrain", "States (dominant)", "What Earth gets there"] + [f"{k} adj." for k in SHARED] + ["Effect"],
      [(t, terrain_count.get(t, 0), earth, *[adj.get(k, 0) for k in SHARED], eff) for t, earth, adj, eff in TERRAIN],
      [12, 10, 50, 8, 8, 9, 9, 9, 11, 30])

rows = []
for s in sorted(states, key=lambda s: (s["id"] or 0)):
    primary, secondary = suggest(s)
    current = ", ".join(f"{k} {int(v)}" for k, v in s["resources"].items())
    rows.append((s["id"], s["name"], s["owner"], s["region"], s["temp"], s["tmin"], s["rain"], s["snow"], s["sand"], s["climate"], s["dominant"],
                 current, " / ".join(primary), ", ".join(secondary), GROUP.get(s["owner"], "")))
sheet(wb, "States", ["State id", "State", "Owner (990)", "Strategic region", "Mean temp", "Coldest month", "Rain", "Snow", "Sandstorm", "Climate", "Dominant terrain",
                     "Current resources (vanilla keys)", "Suggested primary", "Suggested secondary", "Owner's regional material"],
      rows, [8, 26, 9, 26, 8, 9, 7, 7, 9, 16, 12, 30, 20, 34, 22])

sheet(wb, "Method", ["Topic", "Detail"], [
    ("Climate", "Each state takes the strategic region holding most of its provinces. Quarior replaces Runeterra's history/states and map/strategicregions (replace_path), so the live set is Quarior's files with Azir's overrides. The region's twelve weather periods are averaged: temperature midpoint, rain (light + heavy), snow (snow + blizzard) and sandstorm. Rules are applied in the order listed on Climates."),
    ("Terrain", "Dominant terrain = most common province terrain in the state (Quarior map/definition.csv). The map has no snow or tundra terrain, which is why climate comes from weather."),
    ("Suggestion", "Score = climate weight (0-3) + terrain adjustment for each shared resource. The highest is primary; the next two (score > 0) are secondary. Regional materials are placed only in their realm's home states, not by climate."),
    ("Current resources", "Active (uncommented) entries in each state's history file, Quarior files with Azir overrides (313 live states)."),
    ("Status", "Proposal, 8 December 2026. Nothing is implemented. See documentation/Runeterra Regional Resources.md."),
], [18, 120])
wb.save(OUT)
print("saved", OUT, len(rows), "states")
