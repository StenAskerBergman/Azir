"""Static 990 country start and template audit. Run with --write to refresh the register."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

from check_990_naval_start import ROOT, block, direct_blocks, strip_comments

GAME = Path("E:/SteamLibrary/steamapps/common/Hearts of Iron IV")
WORKSHOP = GAME.parents[1] / "workshop/content/394360/3032467701"
REPORT = ROOT / "documentation/technology-990/990 country starting equipment.csv"
PROVINCES = set("ION HJO ZHY SXN BHL".split())


def read(path):
    return strip_comments((ROOT / path).read_text(encoding="utf-8-sig", errors="replace"))


def files(folder):
    result = {}
    for layer in (GAME, WORKSHOP, ROOT):
        assert layer.is_dir(), layer
        for path in (layer / folder).glob("*.txt"):
            result[path.name.lower()] = path
    return result


def definitions(folder, group):
    return {key: body for path in files(folder).values()
            for name, source in direct_blocks(read(path)) if name == group
            for key, body in direct_blocks(source)}


def field(source, key, default=""):
    match = re.search(rf'\b{key}\s*=\s*"?([\w-]+)', source)
    return match[1] if match else default


def grants(source):
    return {key for name, body in direct_blocks(source) if name == "set_technology"
            for key in re.findall(r"(\w+)\s*=\s*1\b", body)}


def startup(tag, history):
    result = set()
    bridge = read("common/on_actions/owb_research_990_on_actions.txt")
    for required, unlocked in re.findall(
            r"has_tech\s*=\s*(\w+)\s*}\s*set_technology\s*=\s*{\s*(\w+)\s*=\s*1", bridge):
        if required in history:
            result.add(unlocked)
    navy = read("common/on_actions/rt_990_naval_and_electronics.txt")
    for key in ("on_actions", "on_startup", "effect", "if", "every_country"):
        navy = block(navy, key)
    for _, branch in direct_blocks(navy):
        if tag in re.findall(r"original_tag\s*=\s*(\w+)", block(branch, "limit")):
            result.update(grants(branch))
    rider = block(read("common/scripted_triggers/rt_ground_rider_triggers.txt"), "rt_ground_rider_country")
    doctrine = read("common/on_actions/rt_land_doctrine_on_actions.txt")
    for key in ("on_actions", "on_startup", "effect"):
        doctrine = block(doctrine, key)
    for key, branch in direct_blocks(doctrine):
        if key != "every_country":
            continue
        if "rt_ground_rider_country" in branch and tag in re.findall(r"\btag\s*=\s*(\w+)", rider):
            result.update(grants(branch))
        if "rt_grant_airship_route" in branch and field(branch, "original_tag") == tag:
            result.update(grants(block(read("common/scripted_effects/rt_airship_route.txt"), "rt_grant_airship_route")))
    return result


def demand(source, units, deployed=False):
    # Include reserves in coverage but count only actual divisions toward full demand.
    divisions = Counter(re.findall(r'\bdivision_template\s*=\s*"([^"]+)"', source))
    assert sum(divisions.values()) == len(re.findall(r'\bdivision\s*=\s*\{', source))
    seen = set()
    totals = Counter()
    for name, body in direct_blocks(source):
        if name != "division_template":
            continue
        template = re.search(r'\bname\s*=\s*"([^"]+)"', body)[1]
        assert template not in seen, template
        seen.add(template)
        copies = divisions[template] if deployed else 1
        for group, layout in direct_blocks(body):
            if group not in ("regiments", "support"):
                continue
            for unit in re.findall(r"(\w+)\s*=\s*\{", layout):
                for key, need in direct_blocks(units[unit]):
                    if key == "need":
                        for family, count in re.findall(r"(\w+)\s*=\s*(\d+)", need):
                            totals[family] += copies * int(count)
    assert not divisions.keys() - seen
    return +totals


def words(values):
    return " ".join(sorted(values))


def check_retirement(tech, units, equipment):
    # Inherited technologies issue the same models as the Support page.
    for study, support, family, tier in (
        ("interwar_antiair", "aa_fireteam_equipment_tech", "anti_air", 1),
        ("antiair2", "aa_fireteam_equipment_tech_2", "anti_air", 2),
        ("interwar_antitank", "anti_tank_equipment_tech_1", "anti_tank", 1),
        ("antitank2", "anti_tank_equipment_tech_2", "anti_tank", 2),
        ("antitank5", "anti_tank_equipment_tech_3", "anti_tank", 3),
        ("railway_gun", "railway_gun_unlock_tech", "railway_gun", 1),
    ):
        model = f"owb_{family}_equipment_{tier}"
        for key in (study, support):
            assert block(tech[key], "enable_equipments").split() == [model], key
        assert field(equipment[model], "archetype") == family + "_equipment"
        assert field(equipment[model.removeprefix("owb_")], "is_buildable") == "no"
    assert "enable_equipments" not in tech["antiair5"]
    for key, body in units.items():
        assert not re.search(r"\bowb_(anti_air|anti_tank|railway_gun)_equipment\b", body), key
    retired = {"artillery", "artillery_brigade", "mot_artillery_brigade", "field_guns"}
    guns = {"artillery_equipment", *(f"artillery_equipment_{i}" for i in range(1, 4))}
    for model in guns:
        assert field(equipment[model], "is_buildable") == field(equipment[model], "active") == "no", model
    for unit in retired:
        assert field(units[unit], "active") == "no", unit
    for key, body in tech.items():
        for enabled in re.findall(r"\benable_(?:equipments|subunits)\s*=\s*\{([^{}]*)\}", body):
            assert not (guns | retired) & set(enabled.split()), key
    for key in ["gw_artillery", "interwar_artillery", *(f"artillery{i}" for i in range(1, 6))]:
        assert field(block(tech[key], "allow"), "always") == "no", key
    for key, body in units.items():
        if re.search(r"\bartillery_equipment\s*=", body):
            assert key in retired, key

    scripts = [ROOT / p for p in (
        "common/ai_templates/generic.txt", "common/ai_strategy/default.txt",
        "common/ideas/MRE.txt", "common/ideas/army_spirits.txt",
        "common/scripted_triggers/XER_regional.txt", "common/on_actions/DEM_on_actions.txt",
        "common/on_actions/MRE_on_actions.txt", "common/special_projects/projects/land_projects.txt")]
    for folder in ("history/units", "history/countries", "common/national_focus", "common/decisions", "events"):
        scripts.extend((ROOT / folder).glob("*.txt"))
    for path in scripts:
        source = read(path)
        assert not re.search(r"\b(?:gw_artillery|artillery_equipment(?:_[123])?|artillery_brigade|"
                             r"mot_artillery_brigade|field_guns|interwar_artillery|artillery[1-5])\b", source), path
        assert not re.search(r"\bartillery\s*=\s*(?:\{|[0-9])", source), path

    ranged = tech["fireteam_weaponry_tech"]
    for key, men, kits in (("rt_volley_company", 300, 12), ("rt_volley_battalion", 500, 24),
                           ("azir_xer_arcane_siege_battery", 500, 36)):
        assert int(field(units[key], "manpower")) == men
        assert int(field(block(units[key], "need"), "fireteam_equipment")) == kits
        if key.startswith("rt_"):
            assert key in block(ranged, "enable_subunits").split()
    assert "fireteam_equipment_1" in block(ranged, "enable_equipments").split()
    for folder, name, test in (
        ("scripted_triggers", "XER_regional", "fireteam_equipment > 11"),
        ("decisions", "XER_regional", "fireteam_equipment > 47"),
        ("decisions", "XER_regional", "fireteam_equipment amount = -36"),
        ("national_focus", "NOX_noxus_focus", "demolitions_equipment_1 amount = 200"),
        ("national_focus", "nazumah_focus", "rt_volley_battalion = 2")):
        assert test in read(f"common/{folder}/{name}.txt"), name
    for path in ("common/on_actions/DEM_on_actions.txt", "common/on_actions/MRE_on_actions.txt", "events/Demacia.txt"):
        assert re.search(r"type\s*=\s*fireteam_equipment_1\s+amount\s*=\s*500\b", read(path)), path


def main():
    owners = {tag for p in (ROOT / "history/states").glob("*.txt") if (tag := field(read(p), "owner"))}
    tags = {tag for p in files("common/country_tags").values()
            for tag in re.findall(r'(?m)^\s*(\w{3})\s*=\s*"', read(p))}
    assert not owners - tags, owners - tags
    histories = {}
    for p in (ROOT / "history/countries").glob("*.txt"):
        src = read(p)
        if grants(src) or field(src, "oob") or (p.name[:3] in owners and field(src, "capital")):
            assert p.name[:3] not in histories, p
            histories[p.name[:3]] = src
    assert not owners - histories.keys()
    tech = definitions("common/technologies", "technologies")
    equipment = definitions("common/units/equipment", "equipments")
    units = definitions("common/units", "sub_units")
    check_retirement(tech, units, equipment)
    orders = files("history/units")
    rows = []
    for tag, src in sorted(histories.items()):
        direct = grants(src)
        active = tag in owners
        extra = startup(tag, direct) if active else set()
        known = direct | extra
        assert not known - tech.keys(), (tag, known - tech.keys())
        models = {model for study in known for name, body in direct_blocks(tech[study])
                  if name == "enable_equipments" for model in re.findall(r"\w+", body)}
        assert not models - equipment.keys(), (tag, models - equipment.keys())
        families = {field(equipment[m], "archetype", m) for m in models
                    if field(equipment[m], "is_buildable") != "no"}
        older = {field(equipment[m], "parent") for m in models} & models
        order = field(src, "oob")
        source = read(orders[order.lower() + ".txt"]) if order else ""
        needs = demand(source, units)
        deployed = demand(source, units, deployed=True)
        assert not needs.keys() - families, (tag, needs.keys() - families)
        slots = field(src, "set_research_slots", "implicit")
        if active:
            assert "infantry_tech_level_tribal" in known
            assert not {"early_fighter", "cv_early_fighter"} & known
            assert (slots == "0") == (tag in {"SHU", "VOI"})
        if tag == "ION":
            assert "interwar_antiair" not in known and "owb_anti_air_equipment_1" not in models
        if tag in {"DEM", "MRE", "SHU", "XER"}:
            assert {"support_weaponry", "fireteam_weaponry_tech"} <= direct
            assert "fireteam_equipment" in families
            for path in (ROOT / "history/units").glob(f"{tag}_*.txt"):
                if "rt_volley_" in read(path):
                    assert not demand(read(path), units).keys() - families, path
        if tag in PROVINCES:
            assert {"infantry_equipment_1", "owb_support_equipment_1"} <= models
            assert "support_tech_level_tribal" in known
            assert "artillery_equipment_1" not in models and "gw_artillery" not in known
            assert "support_tech_level_tribal" in tech["railway_gun_unlock_tech"]
        rows.append(dict(Tag=tag, Status="owner" if active else "history only", Slots=slots,
                         OOB=order, TemplateNeeds=words(needs),
                         FullDivisionDemand=words(f"{k}={v}" for k,v in deployed.items()),
                         Direct=len(direct), StartupOnly=len(extra-direct),
                         Total=len(known), History=words(direct), Startup=words(extra-direct),
                         Models=words(models), SupersededParents=words(older),
                         LegacyWithoutTemplate=words((families - needs.keys()) &
                             {"artillery_equipment", "anti_air_equipment", "support_equipment"})))
    if "--write" in sys.argv:
        with REPORT.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    with REPORT.open(encoding="utf-8", newline="") as stream:
        assert list(csv.DictReader(stream)) == [{k: str(v) for k, v in row.items()} for row in rows], "Refresh register"
    print(f"PASS {len(owners)} owners, {len(rows)-len(owners)} other histories, "
          f"{sum(bool(row['OOB']) for row in rows)} orders, {len(PROVINCES)} provincial checks")


if __name__ == "__main__":
    main()

