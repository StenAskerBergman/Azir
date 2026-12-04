"""Preserve original audio categories for imported OWB research and unit sounds."""
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import ROOT, SOURCE


def build_sound_categories(outputs):
    files = {path.relative_to(ROOT).as_posix(): path.read_bytes()
             for path in (ROOT / "sound").glob("owb_*.asset")}
    files.update({path: data for path, data in outputs.items()
                  if path.startswith("sound/") and path.endswith(".asset")})
    sounds = set()
    for data in files.values():
        for kind, body in direct_blocks(strip_comments(data.decode("utf-8-sig"))):
            if kind.lower() == "soundeffect":
                sounds.add(re.search(r'\bname\s*=\s*"?([\w.-]+)', body)[1])
    categories = []
    assigned = set()
    for path in sorted((SOURCE / "sound").glob("*category.asset")):
        for kind, body in direct_blocks(strip_comments(path.read_text("utf-8-sig"))):
            if kind != "category":
                continue
            groups = dict(direct_blocks(body))
            members = set(groups.get("soundeffects", "").split()) & sounds
            if not members:
                continue
            if overlap := members & assigned:
                raise ValueError(f"OWB sounds assigned to multiple categories: {overlap}")
            assigned.update(members)
            body = body.replace(groups["soundeffects"],
                                "\n" + "".join(f"\t\t{name}\n" for name in sorted(members)) + "\t")
            categories.append(f"category = {{{body}}}")
    if missing := sounds - assigned:
        raise ValueError(f"Imported OWB sounds lack source categories: {missing}")
    outputs["sound/owb_research_categories.asset"] = ("\n".join(categories) + "\n").encode()
    return len(assigned)
