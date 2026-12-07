"""Compare the installed research UI with OWB's page layouts, text and item sprites."""
import argparse
from pathlib import Path
import re

from build_owb_creature_research import basic_panel_texture, source_page_gui
from check_champion_formation_links import strip_comments
from import_owb_creature_equipment import definitions
from import_owb_tech_levels import GAME, ROOT, SOURCE, named_block
from owb_research_ids import NAVAL_MODULE_FAMILIES, inventory
from report_owb_equipment import expand, read_english, source_english
from validate_hoi4_mod import matching_brace
from validate_rt_research_tabs import LAYERS, texture_path


TOKENS = re.compile(r'"(?:\\.|[^"\\])*"|[{}=]|[^\s{}=]+')
LABELS = re.compile(r'\b(?:text|pdx_tooltip)\s*=\s*"([^"]+)"')
ART = re.compile(r'\b(?:spriteType|quadTextureSprite)\s*=\s*"(GFX_\w+)"', re.I)
FONT = re.compile(r'\bfont\s*=\s*"([^"]+)"')


def compare_window(name, original, live, aliases):
    source_tokens = TOKENS.findall(original)
    live_tokens = [aliases.get(token, token) for token in TOKENS.findall(live)]
    if source_tokens != live_tokens:
        index = next((i for i, pair in enumerate(zip(source_tokens, live_tokens))
                      if pair[0] != pair[1]), min(len(source_tokens), len(live_tokens)))
        raise ValueError(f"{name}, token {index}: expected {source_tokens[index:index+5]}, "
                         f"found {live_tokens[index:index+5]}")


def art_bindings(layers, names):
    files = {}
    for priority, layer in enumerate(layers):
        for path in (layer / "interface").rglob("*.gfx"):
            files[path.relative_to(layer)] = priority, path
    pattern = re.compile(r'\b(spriteType|corneredTileSpriteType|frameAnimatedSpriteType|bitmapfont)\s*=\s*(\{)\s*name\s*=\s*"('
                         + "|".join(re.escape(n) for n in sorted(names)) + r')"', re.I)
    records = {}
    for priority, path in sorted(files.values()):
        raw = path.read_text("utf-8-sig")
        if not any(n in raw for n in names):
            continue
        text = strip_comments(raw)
        for match in pattern.finditer(text):
            key = match[3]
            end = matching_brace(text, match.start(2))
            if end is None:
                raise ValueError(f"{path}: unclosed definition for {key}")
            body = text[match.start():end+1].replace("//", "/")
            # The OWB registry redeclares some infantry icons later in the same file.
            source_redeclaration = (path == SOURCE / "interface/z_fallout_technologies.gfx") and key in records and records[key][1] == path
            if key in records and records[key][0] == priority and not source_redeclaration and TOKENS.findall(records[key][2]) != TOKENS.findall(body):
                raise ValueError(f"Conflicting bindings for {key} in {records[key][1]} and {path}")
            records[key] = priority, path, body
    return {key: records[key][2] for key in names}


def verify_art(pairs, preview):
    source_layers, live_layers = (GAME, SOURCE), [*LAYERS, preview]
    originals = art_bindings(source_layers, {key for key, _ in pairs})
    installed = art_bindings(live_layers, {target for _, target in pairs})
    for key, target in sorted(pairs):
        original, live = originals[key], installed[target]
        is_font = original.lower().startswith("bitmapfont")
        # HOI4 declares a font with one path or an ordered list of fallback font files.
        pattern = r'"(gfx/(?:fonts|interface)/[^"]+)"' if is_font else r'\btexturefile\s*=\s*"([^"]+)"'
        src_paths, dst_paths = (re.findall(pattern, script, re.I) for script in (original, live))
        if not src_paths or len(src_paths) != len(dst_paths):
            raise ValueError(f"{key}: source and installed resource paths differ in count")
        aliases = {f'"{target}"': f'"{key}"'}
        for src, dst in zip(src_paths, dst_paths):
            aliases[f'"{dst}"'] = f'"{src}"'
            for suffix in ((".fnt", ".dds") if is_font else ("",)):
                expected = texture_path(src + suffix, source_layers)
                actual = texture_path(dst + suffix, live_layers)
                expected_bytes = expected.read_bytes()
                if key in {"GFX_yellow_tiled_research_bg", "GFX_orange_tiled_research_bg"}:
                    expected_bytes = basic_panel_texture(expected_bytes)
                if expected_bytes != actual.read_bytes():
                    raise ValueError(f"{key}: {actual} differs from {expected}")
        compare_window(key, original, live, aliases)


def verify(preview):
    source_gui = source_page_gui()
    live_gui = strip_comments((preview / "interface/countrytechtreeview.gui").read_text("utf-8-sig"))
    tabs = named_block(source_gui, "containerWindowType", "folder_tabs")
    folders = re.findall(r'\bname\s*=\s*"(\w+)_tab"', tabs)
    widgets = re.findall(r'containerWindowType\s*=\s*\{\s*name\s*=\s*"(techtree_fallout_\w+)"', source_gui)
    if preview.resolve() == ROOT.resolve():
        retired = "fallout_horse_tech_folder"
        if retired in live_gui:
            raise ValueError("The retired Equine Technologies page remains in Azir's research interface")
        folders = [name for name in folders if name != retired]
        widgets = [name for name in widgets if not name.startswith(f"techtree_{retired}_")]
    aliases = {f'"{entry["target"]}_tree"': f'"{key}_tree"' for key, entry in inventory()["technologies"].items()}
    aliases.update({'"owb_levels_32"': '"pipboy_32"', '"owb_monofont_16"': '"monofont_16"',
                    '"owb_monofont_24"': '"monofont_24"'})
    english = source_english()
    live_english = read_english(f for root in (ROOT, preview) for directory in ("english", "replace")
                                for f in sorted((root / "localisation" / directory).rglob("owb*_l_english.yml")))
    grids = label_count = 0
    artwork = set()
    for name in folders + widgets:
        original = named_block(source_gui, "containerWindowType", name)
        live = named_block(live_gui, "containerWindowType", name)
        if name in folders:
            # Only the outer viewport changes to clear the scrollable tab row.
            original = re.sub(r'(\bposition\s*=\s*\{\s*x\s*=\s*0\s+y\s*=\s*)47\b',
                              r'\g<1>95', original, count=1)
            source_labels, live_labels = LABELS.findall(original), LABELS.findall(live)
            if len(source_labels) != len(live_labels):
                raise ValueError(f"{name}: source and installed label counts differ")
            for key, target in zip(source_labels, live_labels):
                if target not in (key, "OWB_" + key) or key not in english or target not in live_english:
                    raise ValueError(f"{name}: invalid English binding {key} -> {target}")
                if expand(english, key) != expand(live_english, target):
                    raise ValueError(f"{name}: English text differs for {target}")
                aliases[f'"OWB_{key}"'] = f'"{key}"'
            label_count += len(source_labels)
            grids += len(re.findall(r'\bgridboxtype\s*=', original, re.I))
            for key in re.findall(r'"GFX_(\w+)"', original):
                aliases[f'"GFX_owb_{key}"'] = f'"GFX_{key}"'
        compare_window(name, original, live, aliases)
        artwork.update(zip(ART.findall(original), ART.findall(live)))
        artwork.update(zip(FONT.findall(original), FONT.findall(live)))
    state_gfx = strip_comments((SOURCE / "interface/z_fallout_technology_folders.gfx").read_text("utf-8-sig"))
    states = {name for name in re.findall(r'\bname\s*=\s*"(GFX_technology_\w+)"', state_gfx)
              if any(name.startswith(f"GFX_technology_{folder}_") for folder in folders)}
    technologies = inventory()["technologies"]
    source_names = set()
    for path in (SOURCE / "interface").rglob("*.gfx"):
        source_names.update(re.findall(r'\bname\s*=\s*"(GFX_\w+_medium)"', path.read_text("utf-8-sig")))
    node_art = set()
    for path in (SOURCE / "common/technologies").glob("*.txt"):
        for key, body in definitions(path.read_text("utf-8-sig"), "technologies").items():
            if key not in technologies or not any(re.search(rf'\bname\s*=\s*{re.escape(folder)}\b', body) for folder in folders):
                continue
            name = f"GFX_{key}_medium"
            if name in source_names:
                node_art.add((name, f'GFX_{technologies[key]["target"]}_medium'))
    if not node_art:
        raise ValueError("No visible research node icons found in OWB")
    verify_art(artwork | node_art | {(name, name) for name in states}, preview)
    # Ship designers use SMI/EMI bindings rather than technology-node sprites.
    module_file = strip_comments((SOURCE / "interface/equipmentdesignermoduleicons.gfx").read_text("utf-8-sig"))
    module_names = set(re.findall(r'\bname\s*=\s*"(GFX_[SE]MI_\w+)"', module_file))
    module_art = set()
    module_count = 0
    for family in NAVAL_MODULE_FAMILIES:
        path = SOURCE / "common/units/equipment/modules" / f"00_ship_modules_{family}.txt"
        for key, body in definitions(path.read_text("utf-8-sig"), "equipment_modules").items():
            candidates = {prefix + item for item in [key, *re.findall(r'\bgfx\s*=\s*(\w+)', body)]
                          for prefix in ("GFX_SMI_", "GFX_EMI_")} & module_names
            if not candidates:
                raise ValueError(f"{key}: no source ship module image")
            module_art.update((name, name) for name in candidates)
            module_count += 1
    verify_art(module_art, preview)
    equipment = inventory()["equipments"]
    equipment_art = {(f"GFX_{key}_medium", f'GFX_{entry["target"]}_medium')
                     for key, entry in equipment.items() if f"GFX_{key}_medium" in source_names}
    verify_art(equipment_art, preview)
    print(f"Matched {len(folders)} research pages, {grids} grids, {label_count} English text and tooltip "
          f"bindings, {len(widgets)} item layouts, {len(artwork)} sprite and font bindings and "
          f"{len(states)} folder-specific item states. Matched {len(node_art)} research node icons and "
          f"{len(module_art)} images across {module_count} ship modules and {len(equipment_art)} equipment icons.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, required=True)
    verify(parser.parse_args().preview)
