"""Stage the OWB research files on the 990 calendar for review before integration."""

import argparse
import re
from pathlib import Path

from build_owb_reference import write_or_check
from import_owb_tech_levels import ROOT, SOURCE


PREVIEW_ONLY = {
    "descriptor.mod",
    "common/bookmarks/990.txt",
    "events/owb_research_test.txt",
    "events/owb_enclave_research_test.txt",
    "events/owb_coring_test.txt",
    "localisation/english/owb_research_scenario_l_english.yml",
}
RESEARCH_DEFINES = "common/defines/zzzz_owb_research.lua"
START_YEAR = re.compile(r'(?m)^\s*date\s*=\s*(\d+)\.1\.1\.12\b')
TECH_DATE = re.compile(r'(\b(?:start_year\s*=|date\s*[<>=]+)\s*"?)(2[23]\d{2})(?=\b)')
CAMPAIGN_DEFINE = re.compile(r'(?m)^NDefines\.NGame\.(?:START_DATE|END_DATE)\s*=.*\n')


def place_rider_logistics(content):
    # OWB lays out supply and railway research horizontally. Keep both rows below mounted warfare on Riders.
    for row, x, expected in (("caravan", 16, 7), ("roads", 18, 4)):
        placement = (rf"name = fallout_vehicle_folder(\s+position = \{{ x = )"
                     rf"@Row_{row} y = @Col_(\d+)(?=\s*\}})")
        content, count = re.subn(
            placement,
            lambda m: f"name = rt_riders_folder{m[1]}{x} y = {8 + 3 * (int(m[2]) - 1)}",
            content,
        )
        if count != expected:
            raise ValueError(f"Expected {expected} vehicle placements in @Row_{row}, found {count}")
    return content


def stage(preview):
    bookmark = "common/bookmarks/990.txt"
    source_year = int(START_YEAR.search((preview / bookmark).read_text("utf-8-sig"))[1])
    target_year = int(START_YEAR.search((ROOT / bookmark).read_text("utf-8-sig"))[1])
    offset = target_year - source_year
    outputs = {}
    changed_dates = 0
    for path in sorted(item for item in preview.rglob("*") if item.is_file()):
        relative = path.relative_to(preview).as_posix()
        if relative in PREVIEW_ONLY:
            continue
        data = path.read_bytes()
        if relative == RESEARCH_DEFINES:
            content, count = CAMPAIGN_DEFINE.subn("", data.decode("utf-8"))
            if count != 2:
                raise ValueError("Expected the two OWB preview campaign date defines")
            data = content.encode("utf-8")
        if relative.startswith("common/technologies/"):
            content, count = TECH_DATE.subn(
                lambda match: match[1] + str(int(match[2]) + offset), data.decode("utf-8")
            )
            if relative == "common/technologies/owb_tech_vehicle.txt":
                content = place_rider_logistics(content)
            changed_dates += count
            data = content.encode("utf-8")
        outputs[relative] = data
    if not changed_dates or RESEARCH_DEFINES not in outputs:
        raise ValueError("The staged source lacks OWB research or its rules")
    return outputs, changed_dates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = args.output.resolve()
    if any(output.is_relative_to(path.resolve()) for path in (ROOT, SOURCE, args.preview)):
        parser.error("Choose a separate staging directory")
    outputs, changed_dates = stage(args.preview)
    if output.exists():
        extra = {path.relative_to(output).as_posix() for path in output.rglob("*") if path.is_file()} - outputs.keys()
        if extra:
            parser.error(f"Staging directory contains unexpected files: {', '.join(sorted(extra))}")
    write_or_check(output, outputs, args.check)
    print(f"Verified {len(outputs)} staged files and {changed_dates} research dates on the 990 calendar.")


if __name__ == "__main__":
    main()
