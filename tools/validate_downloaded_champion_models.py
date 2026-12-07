"""Static integrity check for the downloaded champion model integration."""
import csv
import re
import sys
import types
from collections import Counter, defaultdict
from pathlib import Path

from convert_downloaded_champion_models import CHAMPIONS, CHRISTMAS, PLAN, ROOT, champion_for
from organize_downloaded_champion_models import display_name

addon = Path(r"E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh")
package = types.ModuleType("io_pdx_mesh")
package.__path__ = [str(addon)]
sys.modules[package.__name__] = package
from io_pdx_mesh import pdx_data


def fail(message):
    raise SystemExit(f"FAIL {message}")


def main():
    with PLAN.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    unique = [r for r in rows if r["status"] == "converted"]
    duplicates = [r for r in rows if r["status"] == "duplicate"]
    bad = [r for r in rows if r["status"] not in {"converted", "duplicate"}]
    if bad:
        fail(f"{len(bad)} source entries not converted: {[Path(r['source']).name for r in bad]}")
    if len(unique) != 183 or len(duplicates) != 4:
        fail(f"expected 183 unique models + 4 exact duplicates, got {len(unique)} + {len(duplicates)}")
    if len({r["entity"] for r in unique}) != len(unique):
        fail("two unique models share a selector entity ID")

    all_animation_types = set()
    for path in (ROOT / "gfx" / "models" / "units").glob("*/*.asset"):
        all_animation_types.update(re.findall(r'name\s*=\s*"([A-Za-z0-9_]+_animation)"',
                                              path.read_text(encoding="utf-8-sig", errors="ignore")))
    entity_counts = Counter()
    entity_file = defaultdict(list)
    for path in (ROOT / "gfx" / "entities").glob("*.asset"):
        text = path.read_text(encoding="utf-8-sig", errors="ignore")
        for name in re.findall(r'entity\s*=\s*\{\s*name\s*=\s*"([A-Za-z0-9_]+)"', text):
            entity_counts[name] += 1
            entity_file[name].append(path)

    bones_seen, textures_seen = 0, 0
    for row in unique:
        source = Path(row["source"])
        entity = row["entity"]
        stem = entity.removesuffix("_entity")
        if not source.is_file():
            fail(f"missing archived source: {source}")
        if source.parent == CHAMPIONS and datetime_is_recent(source):
            fail(f"recent model remains unfiled under Champions root: {source.name}")
        if "christmas" in str(source).casefold():
            if row["tag"] != "VOI" or "alternative" not in row["note"].casefold():
                fail(f"Christmas Void model is not a VOI visual alternative: {source.name}")
        elif source.parent.name != display_name(row["champion"]):
            fail(f"source is in the wrong champion folder: {source}")
        if not re.fullmatch(r"[A-Z0-9]{2,4}_infantry_alt_\d+_entity", entity) or not entity.startswith(row["tag"] + "_"):
            fail(f"entity is not a division-designer infantry alternative: {entity}")

        asset = ROOT / "gfx" / "entities" / f"{stem}.asset"
        gfx = ROOT / "gfx" / "entities" / f"{stem}.gfx"
        model_dir = ROOT / "gfx" / "models" / "units" / stem
        mesh_path = model_dir / f"{stem}.mesh"
        if entity_counts[entity] != 1 or entity_file[entity] != [asset]:
            fail(f"entity is absent or registered more than once: {entity}")
        if not all(p.is_file() for p in (asset, gfx, mesh_path)):
            fail(f"missing entity registration or mesh for {entity}")
        asset_text = asset.read_text(encoding="utf-8-sig", errors="ignore")
        gfx_text = gfx.read_text(encoding="utf-8-sig", errors="ignore")
        if f'name = "{entity}"' not in asset_text:
            fail(f"wrong entity name in {asset}")
        if f'file = "gfx/models/units/{stem}/{stem}.mesh"' not in gfx_text:
            fail(f"broken mesh reference in {gfx}")
        anim_types = re.findall(r'type\s*=\s*"([A-Za-z0-9_]+_animation)"', gfx_text)
        if {"idle", "move", "attack", "death"} - set(re.findall(r'id\s*=\s*"([^"]+)"', gfx_text)):
            fail(f"missing required movement state in {gfx}")
        missing_anim = set(anim_types) - all_animation_types
        if missing_anim:
            fail(f"animation type(s) not registered for {entity}: {sorted(missing_anim)}")
        mesh = pdx_data.read_meshfile(str(mesh_path))
        skeleton = mesh.find(".//skeleton")
        if skeleton is None or not 1 <= len(skeleton) <= 50:
            fail(f"skeleton has invalid bone count for {entity}: {0 if skeleton is None else len(skeleton)}")
        bones_seen = max(bones_seen, len(skeleton))
        for material in mesh.findall(".//material"):
            for texture in material.get("diff", []):
                texture_path = model_dir / texture
                if not texture_path.is_file():
                    fail(f"missing material texture {texture_path}")
                textures_seen += 1
        if list(model_dir.glob("*.png")):
            fail(f"temporary PNG remains in model package: {model_dir}")

    faction_counts = Counter(r["tag"] for r in unique)
    if any(not re.fullmatch(r"[A-Z0-9]{2,4}_infantry_alt_\d+_entity", r["entity"]) for r in unique):
        fail("one or more entity names do not follow the game selector convention")
    recent_sources = [p for p in CHAMPIONS.rglob("*.glb")
                      if "overlap" not in p.relative_to(CHAMPIONS).parts and datetime_is_recent(p)]
    if len(recent_sources) != 181:
        fail(f"expected 181 recent GLBs in champion folders, found {len(recent_sources)}")
    if len(list((CHAMPIONS / "overlap").glob("*.glb"))) != 18:
        fail("overlap folder does not contain 18 ambiguous-name GLBs")
    if len(list(CHRISTMAS.glob("*.glb"))) != 6:
        fail("Christmas Void source folder does not contain 6 GLBs")
    print(f"PASS {len(unique)} unique model entities, {len(duplicates)} exact duplicate sources")
    print(f"PASS meshes parse; maximum {bones_seen} bones; {textures_seen} material texture references resolve")
    print(f"PASS faction infantry alternative entities: {dict(sorted(faction_counts.items()))}")
    print("PASS 181 recent sources filed; 18 overlaps separated; 6 Void Christmas sources accounted")


def datetime_is_recent(path):
    from datetime import datetime
    return datetime.fromtimestamp(path.stat().st_mtime).date().isoformat() == "2026-12-02"


if __name__ == "__main__":
    main()
