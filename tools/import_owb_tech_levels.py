"""Install or check OWB's original access technologies and their research screen."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from rt_research_tabs import ROOT, GAME, normalize_layout


WORKSHOP = GAME.parents[1] / "workshop/content/394360"
SOURCE = Path("E:/Local Repo/Runeterra-diagnostics/OWB-5.1.13-baseline")
FOLDER = "fallout_tech_level_folder"
ASSETS = "gfx/interface/owb_baseline"


def research_scene(path: str) -> str | None:
    """Keep campaign wallpapers on the local exports across OWB imports."""
    stem = Path(path).stem
    if stem == "strategic_destruction_bg":
        key = "strategic_destruction"
    elif stem.startswith("techtree_bg_") and stem != "techtree_bg_horse_technology":
        key = stem.removeprefix("techtree_bg_")
    else:
        return None
    scene = f"gfx/interface/techtree/rt_scene_{key}.dds"
    if not (ROOT / scene).is_file():
        raise FileNotFoundError(f"{scene} missing. Run tools/build_rt_research_scenes.ps1")
    return scene


def named_block(text: str, kind: str, name: str) -> str:
    pattern = (rf'(?im)^(?P<i>\t*){kind}\s*=\s*\{{\n(?P=i)\tname\s*=\s*"{name}"'
               rf'[^\n]*\n[\s\S]*?^(?P=i)\}}[ \t]*$')
    matches = list(re.finditer(pattern, text))
    if len(matches) != 1:
        raise ValueError(f"Expected one {kind} named {name}, found {len(matches)}")
    return matches[0][0]


def insert_section(text: str, key: str, content: str, anchor: str) -> str:
    indent = anchor[:len(anchor) - len(anchor.lstrip())]
    start, end = (f"{indent}# {edge} OWB {key}\n" for edge in ("BEGIN", "END"))
    section = start + content.rstrip() + "\n" + end
    if start in text:
        if text.count(start) != 1 or text.count(end) != 1:
            raise ValueError(f"Invalid section markers for {key}")
        left, rest = text.split(start)
        return left + section + rest.split(end)[1]
    if text.count(anchor) != 1:
        raise ValueError(f"Missing or ambiguous {key} anchor")
    return text.replace(anchor, section + anchor)


def source_outputs(source: Path, root: Path) -> dict[str, bytes]:
    def read(rel):
        return (source / rel).read_text(encoding="utf-8-sig")

    outputs = {}
    for file in ("tech_access", "tech_tech_levels"):
        outputs[f"common/technologies/owb_{file}.txt"] = (source / f"common/technologies/{file}.txt").read_bytes()

    levels = read("common/technologies/tech_tech_levels.txt")
    ids = re.findall(r"^\t(\w+)\s*=\s*\{", levels, re.M)
    if len(ids) != 39 or len(set(ids)) != 39:
        raise ValueError("Check updated OWB tech level inventory")
    source_gui = read("interface/countrytechtreeview.gui")
    panel = named_block(source_gui, "containerWindowType", FOLDER)
    roots = set(ids) - set(re.findall(r"leads_to_tech\s*=\s*(\w+)", levels))
    if set(re.findall(r'name = "(\w+)_tree"', panel)) != roots:
        raise ValueError("Source grids do not match access tree roots")
    gui_rel = "interface/countrytechtreeview.gui"
    tags_rel = "common/technology_tags/00_technology.txt"

    def update_existing(rel, transform):
        raw = (root / rel).read_bytes()
        encoding = "utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8"
        result = transform(raw.decode(encoding).replace("\r\n", "\n"))
        if b"\r\n" in raw:
            result = result.replace("\n", "\r\n")
        outputs[rel] = result.encode(encoding)

    original_names = ["GFX_infantry_tech_bg", "GFX_tiled_window_2b_border"] + [
        f"GFX_{color}_tiled_research_bg" for color in ("orange", "green", "blue")]
    for name in original_names:
        panel = panel.replace(f'"{name}"', f'"{name.replace("GFX_", "GFX_owb_")}"')
    panel = panel.replace('"pipboy_32"', '"owb_levels_32"')
    button = named_block(source_gui, "buttonType", FOLDER + "_tab")
    items = "\n\n".join(named_block(source_gui, "containerWindowType", f"techtree_{FOLDER}_{suffix}")
                        for suffix in ("small_item", "item"))

    def update_gui(text):
        text = insert_section(text, "access page", panel,
                              '\t\tcontainerWindowType = {\n\t\t\tname = "folder_tabs"')
        text = insert_section(text, "access tab", button,
                              '\t\t\tbuttonType = {\n\t\t\t\tname = "infantry_folder_tab"')
        text = insert_section(text, "access widgets", items,
                              '\tcontainerWindowType = {\n\t\tname = "techtree_infantry_folder_small_item"')
        return normalize_layout(text)

    update_existing(gui_rel, update_gui)

    def update_tags(text):
        text = insert_section(text, "access category", "\tcivilization_tech_category", "\tlight_air\n")
        return insert_section(text, "access folder", f"\t{FOLDER} = {{\n\t\tledger = civilian\n\t}}",
                              "\tland_doctrine_folder = {")

    update_existing(tags_rel, update_tags)
    gfx = read("interface/z_fallout_technology_folders.gfx")
    icons = read("interface/z_fallout_technologies.gfx")
    bindings = [named_block(icons, "spriteType", f"GFX_{ident}_medium") for ident in ids]
    bindings.append(named_block(gfx, "spriteType", "GFX_subtech_icon"))
    bindings.append(named_block(gfx, "spriteType", f"GFX_{FOLDER}_tab"))
    states = re.findall(rf'name = "(GFX_technology_{FOLDER}_\w+)"', gfx)
    bindings.extend(named_block(gfx, "(?:spriteType|frameAnimatedSpriteType)", name) for name in states)
    for name in original_names:
        kind = "corneredTileSpriteType" if "tiled" in name else "spriteType"
        registry = gfx
        if name == "GFX_tiled_window_2b_border":
            registry = (GAME / "interface/countrytechtreeview.gfx").read_text("utf-8-sig")
        bindings.append(named_block(registry, kind, name).replace(name, name.replace("GFX_", "GFX_owb_")))

    def relocate_texture(match):
        old = Path(match[1]).as_posix()
        if scene := research_scene(old):
            return match[0].replace(match[1], scene)
        src_path = source / old
        if not src_path.is_file():
            if not (GAME / old).is_file():
                raise FileNotFoundError(old)
            return match[0]
        new = ASSETS + "/" + old.removeprefix("gfx/interface/")
        outputs[new] = src_path.read_bytes()
        return match[0].replace(match[1], new)

    gfx_text = re.sub(r'(?i)texturefile\s*=\s*"([^"]+)"', relocate_texture, "\n".join(bindings))
    outputs["interface/owb_tech_levels.gfx"] = ("spriteTypes = {\n" + gfx_text + "\n}\n").encode()
    font = named_block(read("interface/z_fallout_font.gfx"), "bitmapfont", "pipboy_32")
    font = font.replace('"pipboy_32"', '"owb_levels_32"').replace("gfx/fonts/", ASSETS + "/fonts/")
    outputs["interface/owb_tech_level_font.gfx"] = ("spriteTypes = {\n" + font + "\n}\n").encode()
    for ext in ("dds", "fnt"):
        outputs[f"{ASSETS}/fonts/pipboy_32.{ext}"] = (source / f"gfx/fonts/pipboy_32.{ext}").read_bytes()

    loc_dir = "localisation/english/Technology_and_Equipment"
    loc = read(f"{loc_dir}/technology_tech_level_l_english.yml").rstrip() + "\n"
    for file, keys in [
        (f"{loc_dir}/technology_tribal_l_english.yml", ["tribal_tech_access_tech", "tribal_tech_visibility_tech"]),
        (f"{loc_dir}/technology_hidden_l_english.yml", ["blocked_tech"]),
        ("localisation/replace/technology_core_l_english.yml",
         ["civilization_tech_category", "implant_tech_access_tech", "implant_tech_visibility_tech"]),
    ]:
        lines = read(file).splitlines()
        for key in keys:
            selected = [line for line in lines if line.lstrip().split(":")[0] in (key, key + "_desc")]
            if not selected:
                raise ValueError(key)
            loc += "\n".join(selected) + "\n"
    outputs["localisation/english/owb_tech_levels_l_english.yml"] = loc.encode("utf-8-sig")
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    changes = []
    outputs = source_outputs(args.source, ROOT)
    for rel, data in outputs.items():
        path = ROOT / rel
        if path.is_file() and path.read_bytes() == data:
            continue
        changes.append(rel)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if args.check and changes:
        raise SystemExit("OWB baseline differs:\n" + "\n".join(changes))
    print(f"OWB access levels: 39 nodes, 7 access technologies, {len(outputs)} files, {len(changes)} differences.")


if __name__ == "__main__":
    main()
