"""Give every 990 research record and generic land unit a disposition. Run with --check to compare.

The reachability test follows folders, tier records, parents and authored grants in the files.
It cannot replace a native run.
"""
from __future__ import annotations

import csv
import io
import re
import sys
from collections import Counter

from check_990_country_starts import GAME, ROOT, WORKSHOP, block, definitions, direct_blocks, field, read

OUT = ROOT / "documentation/technology-990"
NODES, UNITS = OUT / "990 node dispositions.csv", OUT / "990 generic unit routes.csv"
DECISIONS = {  # Closed pages which wait for a named answer.
    "rt_mythic_relics_folder": "Deferred: read-only record page. Its Darkin and Enchanted entries have no tracked reward.",
    "rt_earned_powers_folder": "Deferred: read-only record page. Opening it lists champion rewards before they are earned.",
}
GENERIC = """infantry owb_militia heavy_infantry spec_ops cavalry rt_light_cavalry rt_mounted_infantry spec_ops_cavalry
rt_barded_beast_riders rt_beastborne_infantry rt_war_beast_battalion rt_colossal_beast_battalion rt_brackern_crystal_riders
rt_creature_scout_company rt_creature_pack_train_company rt_creature_handler_company fireteam_infantry demolitions_infantry
anti_armor_infantry rt_volley_battalion rt_volley_company power_armour power_armour_fireteam_infantry
power_armour_demolitions_infantry power_armour_support rt_elite_armoured_battalion support_robot combat_robot security_robot
super_heavy_robot owb_motorized motorized_heavy_infantry mechanized armored_car light_armor tank chariot_unit
azir_xer_arcane_siege_battery owb_railway_gun anti_tank_company anti_air_support engineer recon recon_company field_hospital
medical_chem_company logistics_company owb_logistics_company owb_maintenance_company fireteam_support demolitions_support
rt_slinger_company rt_archer_company rt_powder_company""".split()
BLOCKED = {
    "tank": "Pairs 32 to 36 cover medium and heavy engines. They need approval.",
    "chariot_unit": "Production routes list it as legacy only. No country has been chosen for it.",
}
SPECIAL = {"azir_xer_arcane_siege_battery": "Xerath special project and its muster decision"}


def files_text(folder):
    path = ROOT / folder
    return [(p.name, read(p.relative_to(ROOT))) for p in sorted(path.rglob("*.txt"))] if path.is_dir() else []


def words(source, key):
    return re.findall(r"\w+", " ".join(re.findall(rf"\b{key}\s*=\s*\{{([^{{}}]*)\}}", source)))


def awarded(source):
    return {k for body in re.findall(r"set_technology\s*=\s*\{([^{}]*)\}", source) for k in re.findall(r"(\w+)\s*=\s*1\b", body)}


def gather():
    tech = {}
    for path in sorted((ROOT / "common/technologies").glob("*.txt")):
        for group, body in direct_blocks(read(path.relative_to(ROOT))):
            if group == "technologies":
                constants = dict(re.findall(r"(?m)^\s*(@\w+)\s*=\s*(-?[\d.]+)", body))
                for key, source in direct_blocks(body):
                    if not constants or "@" in source:
                        source = re.sub(r"@\w+", lambda m: constants.get(m[0], m[0]), source)
                    tech[key] = (path.name, source)
    grants = {}
    for folder in ("history/countries", "events", *(f"common/{n}" for n in (
            "on_actions", "national_focus", "decisions", "scripted_effects", "ideas", "special_projects", "characters"))):
        for name, source in files_text(folder):
            for key in awarded(source):
                grants.setdefault(key, set()).add(name)
    return tech, grants


def reachable(tech, grants, closed):
    parents, cascade = {}, {}
    for key, (_, source) in tech.items():
        for child in re.findall(r"leads_to_tech\s*=\s*(\w+)", source):
            parents.setdefault(child, set()).add(key)
        for child in awarded(source):
            cascade.setdefault(child, set()).add(key)
    known = {key for key in grants if key in tech}

    def ready(key):
        source = tech[key][1]
        pages = re.findall(r"folder\s*=\s*\{\s*name\s*=\s*(\w+)", source)
        gates = " ".join(b for k, b in direct_blocks(source) if k in ("allow", "allow_branch"))
        if not pages or all(page in closed for page in pages) or re.search(r"always\s*=\s*no|is_debug\s*=\s*yes", gates):
            return False
        if any(k == "allow_branch" and b.split() == ["has_tech", "=", key] for k, b in direct_blocks(source)):
            return False  # Shown only to campaigns which already earned it.
        needs = re.findall(r"(\w+)\s*=\s*1\b", " ".join(b for k, b in direct_blocks(source) if k == "dependencies"))
        return set(needs) <= known and (key not in parents or bool(parents[key] & known))

    changed = True
    while changed:
        changed = False
        for key in tech:
            if key not in known and (cascade.get(key, set()) & known or ready(key)):
                known.add(key)
                changed = True
    # The one-time repair can write Advanced records in closed fields. It opens nothing there.
    idle = {k for k in known if k.endswith("_tech_level_advanced") and k.replace("_advanced", "_settler") not in known}
    return known - idle


def localisation():
    text = {}
    for layer in (GAME, WORKSHOP, ROOT):
        paths = sorted((layer / "localisation").rglob("*_l_english.yml"), key=lambda p: ("replace" in p.parts, p.as_posix()))
        for path in paths:
            text.update(re.findall(r'(?m)^\s*([\w.\-]+):\d*\s*"(.*)"', path.read_text(encoding="utf-8-sig", errors="replace")))
    return text


def sprites():
    found = {}
    for layer in (GAME, WORKSHOP, ROOT):
        for path in sorted((layer / "interface").rglob("*.gfx")):
            source = re.sub(r"#[^\n]*", "", path.read_text(encoding="utf-8-sig", errors="replace"))
            for body in re.findall(r"(?i)spriteType\s*=\s*\{([^{}]*)", source):
                name = re.search(r'\bname\s*=\s*"([^"]+)"', body)
                texture = re.search(r'(?i)texturefile\s*=\s*"([^"]+)"', body)
                if name and texture:
                    found[name[1]] = texture[1].replace("\\", "/").replace("//", "/")
    return found


def present(texture):
    return any((layer / texture).is_file() or (layer / texture).with_suffix(".dds").is_file() for layer in (ROOT, WORKSHOP, GAME))


def build():
    tech, grants = gather()
    folders = dict(direct_blocks(block(read("common/technology_tags/00_technology.txt"), "technology_folders")))
    closed = {f for f, body in folders.items() if re.search(r"\bavailable\s*=\s*\{\s*always\s*=\s*no\b", body)}
    known, text, art = reachable(tech, grants, closed), localisation(), sprites()
    rows = []
    for key, (name, source) in tech.items():
        pages = list(dict.fromkeys(re.findall(r"folder\s*=\s*\{\s*name\s*=\s*(\w+)", source)))
        for page in pages or ["(no page)"]:
            label = text.get(key, "")
            icon = f"GFX_{key}_medium"
            missing = [w for w, bad in (("name", not label), ("icon", icon not in art or not present(art[icon]))) if bad]
            gates = " ".join(" ".join(b.split()) for k, b in direct_blocks(source) if k in ("allow", "allow_branch"))
            state = "complete" if key in known and not missing else "incomplete" if key in known else "archived/save-only"
            note = ""
            if page in DECISIONS:
                state, note = "explicitly deferred", DECISIONS[page]
            elif page in closed or page == "(no page)":
                state = "archived/save-only"
                note = "Awarded by script" if key in known else "Closed page"
            elif key not in known:
                needs = re.findall(r"(\w+)\s*=\s*1\b", " ".join(b for k, b in direct_blocks(source) if k == "dependencies"))
                absent = [n for n in needs if n not in known]
                note = "Test record" if "is_debug" in gates else ("Needs " + " ".join(absent)) if absent else "No open parent or authored award"
            elif missing:
                note = "Missing " + " and ".join(missing)
            rows.append({"Page": page, "ID": key, "Name": label, "Disposition": state, "Blocker or note": note,
                         "Icon": art.get(icon, ""), "Source": name})
    equipment = definitions("common/units/equipment", "equipments")
    models = {}
    for key in known:
        for model in words(tech[key][1], "enable_equipments"):
            if model in equipment and field(equipment[model], "is_buildable") != "no":
                models.setdefault(field(equipment[model], "archetype", model), set()).add(model)
    entities = set()
    for layer in (GAME, WORKSHOP, ROOT):
        for path in (layer / "gfx/entities").rglob("*.asset"):
            entities.update(re.findall(r'name\s*=\s*"?(\w+_entity)', path.read_text(encoding="utf-8-sig", errors="replace")))
    units = definitions("common/units", "sub_units")
    ai = " ".join(source for _, source in files_text("common/ai_templates") if "original_tag = GER" not in source)
    result = []
    for unit in GENERIC:
        body = units[unit]
        routes = sorted(k for k in tech if unit in words(tech[k][1], "enable_subunits"))
        opened = [k for k in routes if k in known]
        need = re.findall(r"(\w+)\s*=", dict(direct_blocks(body)).get("need", ""))
        unmet = [n for n in need if n not in models]
        sprite, icon = field(body, "sprite"), f"GFX_unit_{unit}_icon_medium"
        usable = bool(opened) or unit in SPECIAL or field(body, "active") == "yes"
        done = usable and not unmet and f"{sprite}_entity" in entities and icon in art and unit in text
        assert done or unit in BLOCKED, (unit, opened, unmet, sprite, icon in art, unit in text)
        result.append({"ID": unit, "Name": text.get(unit, ""), "Done": "no" if unit in BLOCKED else "yes",
                       "Blocker": BLOCKED.get(unit, ""),
                       "Unlocked by": SPECIAL.get(unit) or " ".join(opened or routes[:1]) or "Active from the start",
                       "Equipment families": " ".join(need), "Families without a source": " ".join(unmet),
                       "AI template": "yes" if re.search(rf"\b{unit}\s*=", ai) else "player only",
                       "Map entity": f"{sprite}_entity", "Counter icon": art.get(icon, "")})
    return rows, result


def main():
    failures = []
    for path, rows in zip((NODES, UNITS), build()):
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        if "--check" not in sys.argv:
            path.write_text(buffer.getvalue(), encoding="utf-8", newline="\n")
        elif path.read_text(encoding="utf-8").replace("\r\n", "\n") != buffer.getvalue():
            failures.append(path.name)
        print(path.name, dict(Counter(row.get("Disposition") or row["Done"] for row in rows)))
        incomplete = [row["ID"] for row in rows if row.get("Disposition") == "incomplete"]
        if incomplete:
            print("  incomplete:", " ".join(incomplete))
    assert not failures, ("Refresh", failures)


if __name__ == "__main__":
    main()
