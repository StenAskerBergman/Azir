"""Gate inherited Quarior aircraft research behind an explicit campaign flag.

The generated files keep Quarior's technology IDs, costs, branches and DLC
conditions. They live at the same relative path to override that dependency.
Run this after updating the installed Quarior patch; review the resulting diff.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path("E:/SteamLibrary/steamapps/workshop/content/394360/3297129305/common/technologies")
TARGET = ROOT / "common/technologies"
FILES = ("air_techs.txt", "bba_air_techs.txt")
FLAG = "rt_general_aircraft_access"


def matching_brace(text: str, opening: int) -> int:
    depth = 0
    quoted = False
    comment = False
    for pos in range(opening, len(text)):
        char = text[pos]
        if char == "\n":
            comment = False
        if comment:
            continue
        if char == "#" and not quoted:
            comment = True
        elif char == '"':
            quoted = not quoted
        elif not quoted:
            depth += (char == "{") - (char == "}")
            if depth == 0:
                return pos
    raise ValueError(f"Unclosed block at {opening}")


def gate_file(source: Path) -> tuple[str, int]:
    raw = source.read_bytes()
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    heads = list(re.finditer(r"(?m)^\t([a-zA-Z0-9_]+) = \{", text))
    edits: list[tuple[int, str]] = []
    for head in heads:
        start = text.index("{", head.start())
        end = matching_brace(text, start)
        body = text[start:end + 1]
        existing = re.search(r"(?m)^\t\tallow_branch = \{", body)
        if existing:
            edits.append((start + existing.end(), f"\n\t\t\thas_country_flag = {FLAG}"))
        else:
            edits.append((start + 1, f"\n\t\tallow_branch = {{ has_country_flag = {FLAG} }}"))
    for position, addition in reversed(edits):
        text = text[:position] + addition + text[position:]
    return "# Azir: inherited aircraft require an explicit access route.\n" + text, len(edits)


def main() -> None:
    for name in FILES:
        source = SOURCE / name
        if not source.is_file():
            raise FileNotFoundError(source)
        generated, count = gate_file(source)
        (TARGET / name).write_bytes(generated.replace("\n", "\r\n").encode("utf-8-sig"))
        print(f"Gated {count} inherited aircraft technologies in {name}")


if __name__ == "__main__":
    main()
