"""Build and check the isolated 990 Piltover unit, equipment and research pilot."""

import argparse
import csv
import hashlib
import re
from pathlib import Path

from build_candidate import HERE, ROOT, safe_write
from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import definitions


BASELINE = HERE / "build"
COUNTRY = "history/countries/PLT - Piltover.txt"
OOB = "history/units/PLT.txt"
STARTING_GRANTS = {
    "infantry_tech_level_tribal", "support_tech_level_tribal", "plt_workshop_arms",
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
    "plt_workshop_arms": "Workshop Arms",
    "plt_workshop_arms_desc": "Issue workshop-made arms to the line infantry and militia.",
    "plt_standardized_firearms": "Standardized Firearms",
    "plt_standardized_firearms_desc": "Equip the same infantry formations with firearms built to a common pattern.",
    "plt_workshop_arms_1": "Workshop Arms",
    "plt_workshop_arms_1_short": "Workshop Arms",
    "plt_workshop_arms_1_desc": "Service arms for equipping line infantry and militia.",
    "plt_standardized_firearms_1": "Standardized Firearms",
    "plt_standardized_firearms_1_short": "Standardized Firearms",
    "plt_standardized_firearms_1_desc": "A standardized replacement for the first workshop arms.",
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


PILOT_TECH = "common/technologies/azir_owb_990_pilot.txt"
PILOT_ARMS = "common/units/equipment/azir_owb_990_pilot.txt"
# Preserve the staged research costs and dates. These source IDs now mean
# slings and bows in Azir, so never export them as pilot unlocks or labels.
ROUTES = (
    ("standard_weaponry_tech", "owb_infantry_equipment_1", "plt_workshop_arms", "rt_field_firearm"),
    ("ballistic_weaponry_tech_1", "ballistic_equipment_1", "plt_standardized_firearms", "rt_city_service"),
)


def pilot_research(infantry):
    entries = []
    for index, (source, old_model, ident, _) in enumerate(ROUTES):
        body = infantry[source]
        for key, value in direct_blocks(infantry[source]):
            if key in {"ai_will_do", "categories", "folder", "on_research_complete", "path", "XOR"}:
                match = next(m for m in re.finditer(rf"(?m)^\s*{re.escape(key)}\s*=\s*\{{", body)
                             if body[m.end():].startswith(value + "}"))
                body = body[:match.start()] + body[match.end() + len(value) + 1:]
        body = body.rstrip().replace(old_model, ident + "_1")
        body += "\n\t\tallow_branch = { original_tag = PLT }\n\t\tai_will_do = { factor = 0 }\n"
        body += f"\t\tfolder = {{ name = infantry_folder position = {{ x = 0 y = {1 + 2 * index} }} }}\n"
        body += "\t\tcategories = { infantry_weapons }\n"
        body += "\t\ton_research_complete = { add_to_variable = { tech_level_ballistic = 1 } }\n"
        if index == 0:
            body += "\t\tpath = { leads_to_tech = plt_standardized_firearms research_cost_coeff = 1 }\n"
        entries.append(f"\t{ident} = {{{body}\t}}\n")
    return ("technologies = {\n" + "".join(entries) + "}\n").encode()


def pilot_arms(staged):
    entries = []
    for index, (_, source, ident, _) in enumerate(ROUTES):
        body = staged[source].replace("owb_infantry_equipment", "infantry_equipment")
        body = re.sub(r"(?m)^[ \t]*parent = \w+\s*$", "", body)
        body = body.replace("metal =", "steel =").replace("water =", "rubber =")
        body = "\n".join(line.rstrip() for line in body.splitlines() if line.strip())
        body = "\n" + body + f"\n\t\tpicture = {ident}\n\t\tcan_be_produced = {{ original_tag = PLT }}\n"
        if index:
            body += "\t\tparent = plt_workshop_arms_1\n"
        entries.append(f"\t{ident}_1 = {{{body}\t}}\n")
    return ("equipments = {\n" + "".join(entries) + "}\n").encode()


def live(path, wrapper):
    return definitions((ROOT / path).read_text(encoding="utf-8-sig"), wrapper)


def verify_chain(payload):
    tech = definitions(payload[PILOT_TECH].decode(), "technologies")
    tech.update(live(LEVELS, "technologies"))
    tech.update(live(SUPPORT, "technologies"))
    units = live(UNITS, "sub_units")
    units.update(live(RECON, "sub_units"))
    equipment = live("common/units/equipment/infantry.txt", "equipments")
    equipment.update(live(SUPPORT_EQUIPMENT, "equipments"))
    equipment.update(definitions(payload[PILOT_ARMS].decode(), "equipments"))
    grants = dict(direct_blocks(strip_comments(payload[COUNTRY].decode("utf-8-sig"))))["set_technology"]
    starting = set(re.findall(r"(\w+)\s*=\s*1\b", grants))
    assert STARTING_GRANTS <= starting and STARTING_GRANTS <= tech.keys()
    assert not starting & (REPLACED_GRANTS | {"plt_standardized_firearms"})
    for study in ("plt_workshop_arms", "plt_standardized_firearms"):
        assert "allow_branch = { original_tag = PLT }" in tech[study]
        model = equipment[study + "_1"]
        assert f"picture = {study}\n" in model
        assert "can_be_produced = { original_tag = PLT }" in model
        assert not re.search(r"\b(?:water|metal)\s*=", model)
    assert "parent =" not in equipment["plt_workshop_arms_1"]
    for study, model, family in (
        ("plt_workshop_arms", "plt_workshop_arms_1", "infantry_equipment"),
        ("plt_standardized_firearms", "plt_standardized_firearms_1", "infantry_equipment"),
        ("support_weaponry", "owb_support_equipment_1", "support_equipment"),
    ):
        assert dict(direct_blocks(tech[study]))["enable_equipments"].split() == [model], study
        assert "is_archetype = yes" in equipment[family], family
        assert re.search(rf"\barchetype\s*=\s*{family}\b", equipment[model]), model
        assert not re.search(r"\b(?:active|is_buildable)\s*=\s*no\b", equipment[model]), model
    assert "parent = plt_workshop_arms_1" in equipment["plt_standardized_firearms_1"]
    assert "leads_to_tech = plt_standardized_firearms" in tech["plt_workshop_arms"]
    assert "start_year = 992" in tech["plt_standardized_firearms"]
    for unit, study, requirements in (
        ("owb_infantry", "plt_workshop_arms", {"infantry_equipment": 25}),
        ("owb_militia", "plt_workshop_arms", {"infantry_equipment": 17}),
        ("recon_company", "recon_company_tech_1", {"infantry_equipment": 8, "support_equipment": 15}),
    ):
        if unit != "recon_company":
            assert re.search(r"\btransport\s*=\s*infantry_equipment\b", units[unit]), unit
        assert any(unit in b.split() and "limit" not in b for k, b in direct_blocks(tech[study])
                   if k == "enable_subunits"), unit
        need = dict(direct_blocks(units[unit]))["need"]
        assert {k: int(v) for k, v in re.findall(r"(\w+)\s*=\s*(\d+)", need)} == requirements, unit
    original = strip_comments((ROOT / OOB).read_text(encoding="utf-8-sig"))
    candidate = dict(direct_blocks(strip_comments(payload[OOB].decode("utf-8-sig"))))
    template = dict(direct_blocks(candidate["division_template"]))
    assert [k for k, _ in direct_blocks(template["regiments"])] == ["owb_infantry"] * 8
    assert [k for k, _ in direct_blocks(template["support"])] == ["recon_company"]
    assert dict(direct_blocks(original))["units"] == candidate["units"]
    assert len(list(direct_blocks(candidate["units"]))) == 7


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "piltover-pilot-ready")
    parser.add_argument("--check", action="store_true", help="Verify an already generated pilot instead of writing it.")
    args = parser.parse_args()
    output = args.output.resolve()
    if output.parent != HERE or output == BASELINE:
        parser.error("Choose a separate output directory directly under diagnostics/owb-990-baseline.")
    needed = {INFANTRY, INFANTRY_EQUIPMENT}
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
    arms = definitions(source_files[INFANTRY_EQUIPMENT], "equipments")
    payload = {
        COUNTRY: piltover_history(), OOB: (BASELINE / "opening-example" / OOB).read_bytes(),
        PILOT_TECH: pilot_research(infantry),
        PILOT_ARMS: pilot_arms(arms),
        "descriptor.mod": b'name="Azir - Piltover 990 Unit and Research Pilot"\nversion="1"\nsupported_version="1.20.*"\ndependencies={ "Runeterra - Azir" }\n',
    }
    gui = (ROOT / GUI).read_bytes()
    newline = b"\r\n" if b"\r\n" in gui else b"\n"
    anchor = newline.join((b"\t\t\tgridboxtype = {", b'\t\t\t\tname = "tech_trucks_tree"'))
    assert gui.count(anchor) == 1 and b'"plt_workshop_arms_tree"' not in gui
    grid = newline.join((b"\t\t\tgridboxtype = {", b'\t\t\t\tname = "plt_workshop_arms_tree"',
                         b"\t\t\t\tposition = { x = 140 y = 410 }", b"\t\t\t\tslotsize = { width = 70 height = 70 }",
                         b'\t\t\t\tformat = "LEFT"', b"\t\t\t}", b"", b""))
    payload[GUI] = gui.replace(anchor, grid + anchor, 1)
    bindings = []
    for _, _, research, icon in ROUTES:
        texture = f"gfx/interface/techtree/{icon}.dds"
        assert (ROOT / texture).is_file(), texture
        for name in (research, research + "_1"):
            bindings.append(f'\tspriteType = {{ name = "GFX_{name}_medium" texturefile = "{texture}" }}\n')
    payload["interface/azir_owb_990_pilot.gfx"] = ("spriteTypes = {\n" + "".join(bindings) + "}\n").encode()
    english = "l_english:\n" + "".join(f' {key}:0 "{value}"\n' for key, value in LABELS.items())
    payload["localisation/english/replace/zzz_azir_piltover_owb_pilot_l_english.yml"] = english.encode("utf-8-sig")
    # The live GUI and staged sources use different line endings.
    for path in (GUI, COUNTRY, PILOT_TECH):
        payload[path] = re.sub(rb"[ \t]+(?=\n)", b"", payload[path].replace(b"\r\n", b"\n"))
    verify_chain(payload)
    for relative, data in payload.items():
        if args.check:
            assert (output / relative).read_bytes() == data, relative
        else:
            safe_write(output, relative, data)
    actual = {file.relative_to(output).as_posix() for file in output.rglob("*") if file.is_file()}
    assert actual == payload.keys(), actual ^ payload.keys()
    print(f"Piltover pilot verified: {len(payload)} files, seven unchanged deployments, five pilot grants, "
          "and Workshop Arms followed by Standardized Firearms in the same infantry equipment family.")


if __name__ == "__main__":
    main()
