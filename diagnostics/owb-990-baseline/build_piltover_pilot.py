"""Build and check the isolated 990 Piltover unit, equipment and research pilot."""

import argparse
import csv
import hashlib
import re
from pathlib import Path

from build_candidate import HERE, ROOT, safe_write
from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import definitions
from import_owb_tech_levels import named_block


BASELINE = HERE / "build"
COUNTRY = "history/countries/PLT - Piltover.txt"
OOB = "history/units/PLT.txt"
STARTING_GRANTS = {
    "infantry_tech_level_tribal", "support_tech_level_tribal", "standard_weaponry_tech",
    "support_weaponry", "recon_company_tech_1",
}
REPLACED_GRANTS = {"infantry_weapons", "infantry_weapons1", "tech_support", "tech_recon"}
INFANTRY = "common/technologies/owb_tech_infantry.txt"
SUPPORT = "common/technologies/owb_support_research.txt"
LEVELS = "common/technologies/owb_tech_tech_levels.txt"
UNITS = "common/units/owb_doctrine_units.txt"
RECON = "common/units/owb_support_non_combat_companies.txt"
INFANTRY_EQUIPMENT = "common/units/equipment/owb_inf_infantry_eq.txt"
SUPPORT_EQUIPMENT = "common/units/equipment/owb_inf_support_eq.txt"
GUI = "interface/countrytechtreeview.gui"
LABELS = {
    "standard_weaponry_tech": "Workshop Arms",
    "standard_weaponry_tech_desc": "Issue workshop-made arms to the line infantry and militia.",
    "ballistic_weaponry_tech_1": "Standardized Firearms",
    "ballistic_weaponry_tech_1_desc": "Equip the same infantry formations with firearms built to a common pattern.",
    "owb_infantry_equipment_1": "Workshop Arms",
    "owb_infantry_equipment_1_short": "Workshop Arms",
    "owb_infantry_equipment_1_desc": "Service arms for equipping line infantry and militia.",
    "ballistic_equipment_1": "Standardized Firearms",
    "ballistic_equipment_1_short": "Standardized Firearms",
    "ballistic_equipment_1_desc": "A standardized replacement for the first workshop arms.",
    "owb_support_equipment_1": "Field Support Kits",
    "owb_support_equipment_1_short": "Field Support Kits",
    "owb_support_equipment_1_desc": "Equipment for reconnaissance and other support companies.",
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def piltover_history():
    current = (ROOT / COUNTRY).read_bytes()
    blocks = list(re.finditer(rb"(?m)^set_technology\s*=\s*\{\r?\n(?P<body>[^{}]*)^\}", current))
    assert len(blocks) == 1, "Expected one top-level Piltover starting research block"
    block = blocks[0]
    body = block["body"]
    existing = {key.decode() for key in re.findall(rb"(?m)^\s*(\w+)\s*=\s*1\b", body)}
    assert REPLACED_GRANTS <= existing and not STARTING_GRANTS & existing
    pattern = rb"(?m)^[ \t]*(?:" + b"|".join(key.encode() for key in sorted(REPLACED_GRANTS)) + rb")\s*=\s*1[^\r\n]*\r?\n"
    retained, removed = re.subn(pattern, b"", body)
    assert removed == len(REPLACED_GRANTS)
    newline = b"\r\n" if b"\r\n" in body else b"\n"
    updated = retained + b"".join(b"\t" + key.encode() + b" = 1" + newline for key in sorted(STARTING_GRANTS))
    return current[:block.start("body")] + updated + current[block.end("body"):]


def pilot_research(standard, firearms, support, recon):
    entries = []
    excluded = {"ai_will_do", "categories", "folder", "on_research_complete", "path", "XOR"}
    for ident, original, year_slot in (
        ("standard_weaponry_tech", standard, 1), ("ballistic_weaponry_tech_1", firearms, 3),
        ("support_weaponry", support, None), ("recon_company_tech_1", recon, None),
    ):
        # Reconstruct direct blocks by span so scalar costs and years retain their source values.
        body = original
        for key, value in direct_blocks(original):
            if key in excluded or (key == "enable_subunits" and "owb_hq_recon" in value):
                match = next(m for m in re.finditer(rf"(?m)^\s*{re.escape(key)}\s*=\s*\{{", body)
                             if body[m.end():].startswith(value + "}"))
                body = body[:match.start()] + body[match.end() + len(value) + 1:]
        body = body.rstrip() + "\n\t\tallow_branch = { original_tag = PLT }\n\t\tai_will_do = { factor = 0 }\n"
        if year_slot is not None:
            body += f"\t\tfolder = {{ name = infantry_folder position = {{ x = 0 y = {year_slot} }} }}\n"
            body += "\t\tcategories = { infantry_weapons }\n"
            body += "\t\ton_research_complete = { add_to_variable = { tech_level_ballistic = 1 } }\n"
        if ident == "standard_weaponry_tech":
            body += "\t\tpath = { leads_to_tech = ballistic_weaponry_tech_1 research_cost_coeff = 1 }\n"
        entries.append(f"\t{ident} = {{{body}\t}}\n")
    return ("technologies = {\n" + "".join(entries) + "}\n").encode()


def verify_chain(payload):
    tech = definitions(payload["common/technologies/azir_owb_990_pilot.txt"].decode(), "technologies")
    tech.update(definitions((ROOT / LEVELS).read_text(encoding="utf-8-sig"), "technologies"))
    subunits = definitions(payload["common/units/azir_owb_990_pilot.txt"].decode(), "sub_units")
    subunits.update(definitions((ROOT / RECON).read_text(encoding="utf-8-sig"), "sub_units"))
    equipment = {}
    for relative in (INFANTRY_EQUIPMENT, SUPPORT_EQUIPMENT):
        equipment.update(definitions((ROOT / relative).read_text(encoding="utf-8-sig"), "equipments"))
    assert STARTING_GRANTS <= tech.keys()
    assert "owb_infantry_equipment_1" in dict(direct_blocks(tech["standard_weaponry_tech"]))["enable_equipments"].split()
    assert "ballistic_equipment_1" in dict(direct_blocks(tech["ballistic_weaponry_tech_1"]))["enable_equipments"].split()
    assert "owb_support_equipment_1" in dict(direct_blocks(tech["support_weaponry"]))["enable_equipments"].split()
    assert "owb_infantry" in dict(direct_blocks(tech["standard_weaponry_tech"]))["enable_subunits"].split()
    assert any("recon_company" in body.split() for key, body in direct_blocks(tech["recon_company_tech_1"])
               if key == "enable_subunits")
    assert any("leads_to_tech = ballistic_weaponry_tech_1" in body for key, body in direct_blocks(tech["standard_weaponry_tech"])
               if key == "path")
    assert "start_year = 992" in tech["ballistic_weaponry_tech_1"]
    for unit, family, models in (
        ("owb_infantry", "owb_infantry_equipment", ("owb_infantry_equipment_1", "ballistic_equipment_1")),
        ("recon_company", "owb_support_equipment", ("owb_support_equipment_1",)),
    ):
        assert re.search(rf"\b{family}\s*=", dict(direct_blocks(subunits[unit]))["need"])
        assert family in equipment
        for model in models:
            assert re.search(rf"\barchetype\s*=\s*{family}\b", equipment[model])
    original = strip_comments((ROOT / OOB).read_text(encoding="utf-8-sig"))
    candidate = strip_comments(payload[OOB].decode("utf-8-sig"))
    old_spawns = dict(direct_blocks(original))["units"]
    new_spawns = dict(direct_blocks(candidate))["units"]
    assert old_spawns == new_spawns and len(list(direct_blocks(new_spawns))) == 7


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "piltover-pilot-ready")
    parser.add_argument("--check", action="store_true", help="Verify an already generated pilot instead of writing it.")
    args = parser.parse_args()
    output = args.output.resolve()
    if output.parent != HERE or output == BASELINE:
        parser.error("Choose a separate output directory directly under diagnostics/owb-990-baseline.")
    needed = {INFANTRY, SUPPORT, UNITS}
    source_files = {}
    with (BASELINE / "file-manifest.csv").open(encoding="utf-8-sig", newline="") as manifest:
        for row in csv.DictReader(manifest):
            relative = row["path"]
            if relative not in needed:
                continue
            source = (BASELINE / "stage" / relative).read_bytes()
            if sha256(source) != row["staged_sha256"]:
                raise ValueError(f"Source manifest mismatch: {relative}")
            source_files[relative] = source.decode("utf-8-sig")
    infantry = definitions(source_files[INFANTRY], "technologies")
    support = definitions(source_files[SUPPORT], "technologies")
    units = definitions(source_files[UNITS], "sub_units")
    assert all("active = no" in units[key] for key in ("owb_infantry", "owb_militia"))
    unit_text = "sub_units = {\n" + "".join(f"\t{key} = {{{units[key]}}}\n" for key in ("owb_infantry", "owb_militia")) + "}\n"
    payload = {
        COUNTRY: piltover_history(), OOB: (BASELINE / "opening-example" / OOB).read_bytes(),
        "common/technologies/azir_owb_990_pilot.txt": pilot_research(
            infantry["standard_weaponry_tech"], infantry["ballistic_weaponry_tech_1"],
            support["support_weaponry"], support["recon_company_tech_1"],
        ),
        "common/units/azir_owb_990_pilot.txt": unit_text.encode(),
        "descriptor.mod": b'name="Azir - Piltover 990 Unit and Research Pilot"\nversion="1"\nsupported_version="1.20.*"\ndependencies={ "Runeterra - Azir" }\n',
    }
    gui = (ROOT / GUI).read_bytes()
    newline = b"\r\n" if b"\r\n" in gui else b"\n"
    anchor = newline.join((b"\t\t\tgridboxtype = {", b'\t\t\t\tname = "tech_trucks_tree"'))
    assert gui.count(anchor) == 1 and b'"standard_weaponry_tech_tree"' not in gui
    grid = newline.join((b"\t\t\tgridboxtype = {", b'\t\t\t\tname = "standard_weaponry_tech_tree"',
                         b"\t\t\t\tposition = { x = 140 y = 410 }", b"\t\t\t\tslotsize = { width = 70 height = 70 }",
                         b'\t\t\t\tformat = "LEFT"', b"\t\t\t}", b"", b""))
    payload[GUI] = gui.replace(anchor, grid + anchor, 1)
    bindings = []
    stage = BASELINE / "stage"
    research_art = (stage / "interface/owb_creature_research.gfx").read_text(encoding="utf-8-sig")
    for research, equipment in (
        ("standard_weaponry_tech", "owb_infantry_equipment_1"),
        ("ballistic_weaponry_tech_1", "ballistic_equipment_1"),
        ("support_weaponry", "owb_support_equipment_1"),
    ):
        texture = re.search(rf'name = "GFX_{research}_medium"\s+texturefile = "([^"]+)"', research_art)[1]
        payload[texture] = (BASELINE / "stage" / texture).read_bytes()
        for name in (research, equipment):
            bindings.append(f'\tspriteType = {{ name = "GFX_{name}_medium" texturefile = "{texture}" }}\n')
    counters = (stage / "interface/owb_doctrine_counters.gfx").read_text(encoding="utf-8-sig")
    for unit in ("owb_infantry", "owb_militia"):
        for size in ("medium", "medium_white", "small"):
            block = named_block(counters, "spriteType", f"GFX_unit_{unit}_icon_{size}")
            texture = re.search(r'(?i)texturefile\s*=\s*"([^"]+)"', block)[1]
            payload[texture] = (stage / texture).read_bytes()
            bindings.append(block + "\n")
    payload["interface/azir_owb_990_pilot.gfx"] = ("spriteTypes = {\n" + "".join(bindings) + "}\n").encode()
    english = "l_english:\n" + "".join(f' {key}:0 "{value}"\n' for key, value in LABELS.items())
    payload["localisation/english/replace/zzz_azir_piltover_owb_pilot_l_english.yml"] = english.encode("utf-8-sig")
    verify_chain(payload)
    for relative, data in payload.items():
        if args.check:
            assert (output / relative).read_bytes() == data, relative
        else:
            safe_write(output, relative, data)
    actual = {file.relative_to(output).as_posix() for file in output.rglob("*") if file.is_file()}
    assert actual == payload.keys(), actual ^ payload.keys()
    print(f"Piltover pilot verified: {len(payload)} files, seven unchanged deployments, five OWB grants, "
          "and Workshop Arms followed by Standardized Firearms in the same infantry equipment family.")


if __name__ == "__main__":
    main()
