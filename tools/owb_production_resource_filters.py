"""Add imported resource filters to the preview's production equipment window."""
import re

from import_owb_tech_levels import GAME, ROOT, SOURCE, WORKSHOP
from validate_hoi4_mod import matching_brace

LAYERS = (GAME, WORKSHOP / "3032467701", WORKSHOP / "3297129305", ROOT)
RESOURCES = ("water", "energy", "metal", "composites", "circuitry", "advanced")


def block(text, kind, name):
    pattern = rf'\b{kind}\s*=\s*(\{{)\s*name\s*=\s*"{re.escape(name)}"'
    matches = list(re.finditer(pattern, text, re.I))
    if len(matches) != 1:
        raise ValueError(f"Expected one {kind} {name}, found {len(matches)}")
    match = matches[0]
    end = matching_brace(text, match.start(1))
    if end is None:
        raise ValueError(f"Unclosed {kind} {name}")
    return match.start(), end + 1, text[match.start():end+1]


def build_production_resource_filters(outputs):
    relative = "interface/countryproductionlineview.gui"
    paths = [root / relative for root in LAYERS if (root / relative).is_file()]
    if not paths:
        raise ValueError("Missing production interface")
    gui = outputs.get(relative, paths[-1].read_bytes()).decode("utf-8-sig")
    source = (SOURCE / relative).read_text("utf-8-sig")
    start, end, window = block(gui, "containerWindowType", "production_equipment_window_military")
    rstart, rend, resources = block(window, "containerWindowType", "resources")
    resources, count = re.subn(r'size\s*=\s*\{\s*width\s*=\s*462\s+height\s*=\s*35\s*\}',
                                'size = { width = 462 height = 70 }', resources, count=1)
    if count != 1:
        raise ValueError("Review production resource window dimensions")
    _, _, original = block(source, "containerWindowType", "resources")
    pieces = []
    for i, name in enumerate(RESOURCES):
        for kind, suffix, dx in (("iconType", "icon", 0), ("buttonType", "checkbox", 28)):
            _, _, item = block(original, kind, f"{name}_{suffix}")
            item, count = re.subn(r'position\s*=\s*\{[^}]*\}',
                                  f'position = {{ x = {i*66+dx} y = {37 if suffix == "icon" else 36} }}', item, count=1)
            if count != 1:
                raise ValueError(f"Missing position for {name}_{suffix}")
            if suffix == "icon":
                item, count = re.subn(r'\bframe\s*=\s*\d+', f'frame = {8+i}', item, count=1)
                if count != 1:
                    raise ValueError(f"Missing icon frame for {name}")
            pieces.append(item)
    resources = resources[:-1] + "\n" + "\n".join(pieces) + "\n\t\t}"
    window = window[:rstart] + resources + window[rend:]
    estart, eend, equipment = block(window, "containerWindowType", "equipments")
    equipment, count = re.subn(r'position\s*=\s*\{\s*x\s*=\s*0\s+y\s*=\s*85\s*\}',
                               'position = { x=0 y=120 }', equipment, count=1)
    if count != 1:
        raise ValueError("Review production equipment viewport position")
    window = window[:estart] + equipment + window[eend:]
    gui = gui[:start] + window + gui[end:]
    for name in RESOURCES:
        block(window, "iconType", name + "_icon")
        block(window, "buttonType", name + "_checkbox")
    outputs[relative] = gui.encode("utf-8")
