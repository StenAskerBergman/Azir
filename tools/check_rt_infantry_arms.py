"""Verify the live infantry family, research rewards and research/production artwork."""

import re

from PIL import Image
from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import GAME, ROOT, WORKSHOP


def read(path):
    return strip_comments(path.read_text(encoding="utf-8-sig", errors="replace"))


def effective(folder):
    files = {}
    for root in (GAME, WORKSHOP / "3032467701", ROOT):
        files.update({p.name: p for p in (root / folder).glob("*.txt")})
    return files.values()


def records(paths, wrapper):
    for path in paths:
        for key, body in direct_blocks(read(path)):
            if key == wrapper:
                yield from direct_blocks(body)


def field(body, key):
    match = re.search(r"\b" + key + r"\s*=\s*(\w+)", body)
    return match[1] if match else None


def main():
    family = "infantry_equipment"
    models = {}
    roots = []
    for key, body in records(effective("common/units/equipment"), "equipments"):
        if key == family:
            roots.append(body)
        if field(body, "archetype") == family:
            assert key not in models, key
            models[key] = body
    assert len(roots) == 1 and field(roots[0], "is_archetype") == "yes"
    assert field(roots[0], "is_buildable") == "no"
    for folder in ("common", "events", "history"):
        for path in (ROOT / folder).rglob("*.txt"):
            if path.is_file() and b"owb_infantry_equipment" in path.read_bytes():
                assert not re.search(r"\bowb_infantry_equipment\b", read(path)), path
    for tag in ("HAR", "MUD"):
        candidates = [
            path for path in (ROOT / "history/countries").glob(f"{tag} - *.txt")
            if read(path).strip()
        ]
        assert len(candidates) == 1, (tag, candidates)
        assert field(read(candidates[0]), "infantry_weapons") == "1", tag
    for key in models:
        seen = set()
        while key:
            assert key in models and key not in seen, key
            seen.add(key)
            key = field(models[key], "parent")

    units = dict(records(effective("common/units"), "sub_units"))
    for key, count in {"infantry": 100, "owb_infantry": 25, "heavy_infantry": 25,
                       "recon_company": 8, "rt_mounted_infantry": 100,
                       "rt_elite_armoured_battalion": 20}.items():
        need = dict(direct_blocks(units[key]))["need"]
        assert field(need, family) == str(count), key
    assert field(units["infantry"], "manpower") == "1000"
    assert field(units["owb_infantry"], "manpower") == "25"  # existing saved formations
    assert "category_leg_infantry" not in dict(direct_blocks(units["infantry"]))["categories"].split(), (
        "Starting infantry now receives the category bonus. Remove the direct modifier to avoid stacking.")

    tech_dir = ROOT / "common/technologies"
    unlocks = {}
    bonuses = set()
    for tech, body in records([tech_dir / "infantry.txt", tech_dir / "owb_tech_infantry.txt"], "technologies"):
        effects = dict(direct_blocks(body))
        if tech in {"slingshot_weaponry_tech", "melee_weaponry_tech_1"}:
            assert set(effects["enable_subunits"].split()) == {"owb_militia", "infantry"}, tech
        if "category_leg_infantry" in effects:
            assert effects["infantry"].split() == effects["category_leg_infantry"].split(), tech
            bonuses.add(tech)
        for kind, values in direct_blocks(body):
            if kind == "enable_equipments":
                for model in values.split():
                    if model in models:
                        unlocks[model] = tech
    legacy = {f"infantry_equipment_{i}" for i in range(4)}
    assert len(bonuses) == 7, bonuses
    retired = {f"melee_equipment_{i}" for i in range(1,5)}
    assert len(unlocks) == 17 and legacy <= unlocks.keys() == models.keys() - retired, unlocks
    for key in retired:
        assert field(models[key], "is_buildable") == "no"
    original = dict(records([tech_dir / "infantry.txt"], "technologies"))
    for i, (study, filename) in enumerate(zip(
        ("infantry_weapons", "infantry_weapons1", "improved_infantry_weapons", "advanced_infantry_weapons"),
        ("infantry_equipment_0", "infantry1", "infantry2", "infantry3"), strict=True)):
        model = f"infantry_equipment_{i}"
        assert model in dict(direct_blocks(original[study]))["enable_equipments"].split()
        assert unlocks[model] == field(models[model], "picture") == f"melee_weaponry_tech_{i+1}"
        assert (ROOT / f"gfx/interface/technologies/{filename}.dds").read_bytes() == (
            ROOT / f"gfx/interface/techtree/rt_infantry_icon_melee_weaponry_tech_{i+1}.dds").read_bytes()
    gfx = read(ROOT / "interface/owb_creature_research.gfx")
    sprites = dict(re.findall(r'name\s*=\s*"GFX_(\w+)_medium"\s*texturefile\s*=\s*"([^"]+)"', gfx))
    for key, tech in unlocks.items():
        picture = field(models[key], "picture")
        assert key in legacy or picture == tech, (key, tech, picture)
        assert (ROOT / sprites[picture]).is_file(), picture
    icons = {"slingshot_weaponry_tech", "bow_weaponry_tech", "longbow_weaponry_tech",
             "ballistic_weaponry_tech_3", "ballistic_weaponry_tech_4", "energy_weaponry_tech_1",
             "energy_weaponry_tech_3", "energy_weaponry_tech_4", "energy_weapon_emitter_tech",
             "custom_built_capacitors"}
    for key in icons:
        path = ROOT / f"gfx/interface/techtree/rt_arms_{key}.dds"
        assert ROOT / sprites[key] == path, key
        for tag in ("ARB", "PLT", "SHI"):
            assert sprites.get(f"{tag}_{key}", sprites[key]) == sprites[key], (tag, key)
        with Image.open(path) as icon:
            assert icon.size == (60, 60) and icon.getchannel("A").getextrema() == (0, 255), key
    print(f"One infantry family, {len(unlocks)} model grants, six unit checks, "
          f"{len(bonuses)} infantry bonuses and {len(icons)} new icons passed.")


if __name__ == "__main__":
    main()
