"""Register what each opening country may study, already knows, can build and holds in stock.

Design record only. It grants nothing in the campaign. Run with --check to compare the file.
"""
from __future__ import annotations

import csv
import io
import re
import sys

import build_rt_schools_and_armies as schools
from check_990_country_starts import (ROOT, block, definitions, direct_blocks, field, files, grants,
                                      read, startup)

OUT = ROOT / "documentation/technology-990/990 country capabilities.csv"
EVIDENCE = ROOT / "documentation/technology-990/World Capability Evidence.csv"
# Discipline: record prefix, evidence family, whether the family speaks for the discipline directly.
DISCIPLINES = {
    "Infantry": ("infantry", "Armory and formations", True),
    "Protective armour": ("power_armour", "Armory and formations", False),
    "Special Forces": ("special_forces", "Armory and formations", False),
    "Siege Train": ("support", "Field engineering and siege", True),
    "Industry": ("tools", "Industry and civil works", True),
    "Construction": ("habitation", "Industry and civil works", True),
    "Prospecting": ("exploitation", "Industry and civil works", False),
    "Signals and Instruments": ("electronics", "Information and command", True),
    "Constructs": ("robotics", "Industry and civil works", None),
    "Roads and Vehicles": ("vehicles", "Supply and transport", True),
    "Creatures": ("creatures", "Supply and transport", None),
    "Air": ("air", "Air and aerial defense", True),
    "Naval": ("naval", "Maritime warfare", True),
}
TIERS = {"tribal": "Basic", "settler": "Intermediate", "advanced": "Advanced", "scientific": "Sophisticated"}
CODES = {code: name for code, name in schools.FIELD_CODES.items()}
MACHINES = {"PLT", "ZAU"}  # Authored construct records in their country histories.


def opening(tag: str) -> set[str]:
    """Levels granted by the research-school startup file."""
    order = list(TIERS)
    return {f"{CODES[code]}_tech_level_{step}" for (code, tier), tags in schools.OPENING.items()
            if tag in tags for step in order[:tier]}


def judge(tag, family, direct, evidence, discipline):
    row = evidence.get((tag, family))
    if discipline == "Constructs":
        return ("documented", "Authored construct records and workshops.", "history/countries") if tag in MACHINES else (
            "unknown", "", "")
    if discipline == "Creatures":
        riders = block(read("common/scripted_triggers/rt_ground_rider_triggers.txt"), "rt_ground_rider_country")
        return ("documented", "Listed among the ten national rider routes.",
                "common/scripted_triggers/rt_ground_rider_triggers.txt") if tag in re.findall(r"\btag\s*=\s*(\w+)", riders) else (
            "unknown", "", "")
    if not row or row["Status"] == "unreviewed":
        return "unknown", "", ""
    text, source = row["Evidence and scope"], row["Source"]
    if row["Status"] == "absent with evidence":
        return "documented absent", text, source
    status = "documented" if direct else "inferred"
    return status + (", restricted" if row["Status"] == "restricted" else ""), text, source


def rows() -> list[dict]:
    evidence = {(r["Tag"], r["Capability"]): r for r in csv.DictReader(EVIDENCE.open(encoding="utf-8-sig"))}
    owners = {t for p in (ROOT / "history/states").glob("*.txt") if (t := field(read(p), "owner"))}
    names = {}
    for p in (ROOT / "history/countries").glob("*.txt"):
        if p.name[:3] in owners and field(read(p), "capital"):
            names.setdefault(p.name[:3], p)
    tech = definitions("common/technologies", "technologies")
    equipment = definitions("common/units/equipment", "equipments")
    result = []
    for tag in sorted(owners):
        source = read(names[tag])
        known = grants(source) | startup(tag, grants(source)) | opening(tag)
        models = {m for study in known if study in tech for key, body in direct_blocks(tech[study])
                  if key == "enable_equipments" for m in re.findall(r"\w+", body)}
        families = sorted({field(equipment[m], "archetype", m) for m in models
                           if m in equipment and field(equipment[m], "is_buildable") != "no"})
        stock = [f"{field(body, 'type')}={field(body, 'amount')}" for key, body in direct_blocks(source)
                 if key == "add_equipment_to_stockpile"]
        slots = field(source, "set_research_slots", "2")
        for discipline, (prefix, family, direct) in DISCIPLINES.items():
            status, scope, where = judge(tag, family, direct, evidence, discipline)
            level = [name for suffix, name in TIERS.items() if f"{prefix}_tech_level_{suffix}" in known]
            if prefix in schools.FIELDS:
                access = "School: " + schools.FIELDS[prefix][4]
            elif prefix == "naval":
                access = "Naval school: controlled coast, then a dockyard"
            elif prefix == "air":
                access = "Named reward only"
            elif prefix == "creatures":
                access = "National rider route" if status == "documented" else "Husbandry page where its conditions hold"
            else:
                access = "National armour design only"
            result.append({
                "Tag": tag, "Discipline": discipline, "Evidence": status,
                "Design estimate": "Generic Advanced (estimate, not a grant)" if status == "unknown" else "See evidence",
                "Access route": access, "Known at the start": level[-1] if level else "None",
                "Research slots": slots,
                "Production families at the start": " ".join(families) if discipline == "Infantry" else "",
                "Issued stock": " ".join(stock) if discipline == "Infantry" else "",
                "Evidence and scope": scope, "Source": where})
    return result


def main() -> None:
    data = rows()
    assert len({(r["Tag"], r["Discipline"]) for r in data}) == len(data)
    assert len(data) == 62 * len(DISCIPLINES), len(data)
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=data[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    if "--check" in sys.argv:
        assert OUT.read_text(encoding="utf-8").replace("\r\n", "\n") == buffer.getvalue(), "Refresh the register"
    else:
        OUT.write_text(buffer.getvalue(), encoding="utf-8", newline="\n")
    counts = {}
    for row in data:
        counts[row["Evidence"]] = counts.get(row["Evidence"], 0) + 1
    print(f"Country capabilities PASS: 62 countries, {len(DISCIPLINES)} disciplines, {counts}")


if __name__ == "__main__":
    main()
