"""Merge OWB research enum and synchronized tokens into the preview registries."""
from pathlib import Path
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import GAME, ROOT, SOURCE, WORKSHOP
from validate_hoi4_mod import matching_brace

LAYERS = (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT)
ENUM = "script_enum_equipment_bonus_type"


def _enum_body(text, name):
    body = dict(direct_blocks(strip_comments(text))).get(name)
    if body is None:
        raise ValueError(f"Missing {name} registry")
    return set(re.findall(r"\b\w+\b", body))


def _tokens(text):
    values = set()
    for line in text.splitlines():
        token = line.partition("#")[0].strip()
        if token:
            if not re.fullmatch(r"\w+", token):
                raise ValueError(f"Unexpected synchronized token format: {token}")
            values.add(token)
    return values


def build_registries(catalog, outputs):
    """Emit a merged script_enums.txt and additive token file; preserve host entries."""
    relative = "common/script_enums.txt"
    candidates = [root / relative for root in LAYERS if (root / relative).is_file()]
    if not candidates:
        raise ValueError("Missing effective host script enums")
    host = outputs.get(relative, candidates[-1].read_bytes()).decode("utf-8-sig")
    source = (SOURCE / relative).read_text("utf-8-sig")
    original = _enum_body(host, ENUM)
    source_names = _enum_body(source, ENUM)
    equipment = catalog["equipments"]
    imported = {equipment[name]["target"] if name in equipment else name for name in source_names}
    # Include every imported equipment ID: many source technology/idea bonuses
    # target a specific model, not just its archetype or category.
    imported.update(item["target"] for item in equipment.values())
    added = sorted(imported - original)
    match = re.search(r"(?m)^\s*" + ENUM + r"\s*=\s*(\{)", host)
    if not match:
        raise ValueError(f"Missing host {ENUM}")
    end = matching_brace(host, match.start(1))
    if end is None:
        raise ValueError(f"Unclosed host {ENUM}")
    merged = host[:end] + "\n\t# OWB preview equipment families and models\n" + "".join(
        f"\t{name}\n" for name in added) + host[end:]
    assert original | imported <= _enum_body(merged, ENUM)
    outputs[relative] = merged.encode("utf-8")

    files = {}
    for layer in LAYERS:
        for path in (layer / "common/synchronized_dynamic_tokens").glob("*.txt"):
            files[path.name.lower()] = path
    host_tokens = set()
    for path in files.values():
        host_tokens.update(_tokens(path.read_text("utf-8-sig")))
    source_tokens = _tokens((SOURCE / "common/synchronized_dynamic_tokens/tokens.txt").read_text("utf-8-sig"))
    mapped = set(source_tokens)
    for domain in ("equipments", "sub_units"):
        for token in source_tokens & catalog[domain].keys():
            mapped.add(catalog[domain][token]["target"])
    mapped.update(catalog["sub_units"][name]["target"] for name in ("infantry", "motorized"))
    missing = sorted(mapped - host_tokens)
    outputs["common/synchronized_dynamic_tokens/zz_owb_research_tokens.txt"] = (
        "# OWB research identifiers absent from the host token registry.\n" + "\n".join(missing) + "\n"
    ).encode("utf-8")
    assert mapped <= host_tokens | _tokens(outputs["common/synchronized_dynamic_tokens/zz_owb_research_tokens.txt"].decode())
    print(f"OWB registries: {len(added)} enum additions, {len(missing)} synchronized token additions.")
