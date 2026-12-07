"""Build the Runeterra land-doctrine icons from Riot Data Dragon art.

Run with: python -B tools/build_rt_doctrine_icons.py
Requires Pillow and ImageMagick's ``magick`` command. Source PNGs stay in the
local diagnostic cache; only 64x64 DDS files enter the mod.
"""

from __future__ import annotations

import io
import json
import re
import subprocess
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
VERSION = "16.23.1"
CDN = f"https://ddragon.leagueoflegends.com/cdn/{VERSION}"
OUT = ROOT / "gfx/interface/doctrines/icons"
GFX = ROOT / "interface/rt_land_doctrine.gfx"
REGISTER = ROOT / "documentation/Runeterra Doctrine Icon Register.md"
CACHE = Path("E:/Local Repo/Runeterra-diagnostics/doctrine-ability-icons")

# Each entry is technology ID: (champion Data Dragon ID, P/Q/W/E/R slot).
# Images are visual metaphors for the effect, not proof that the country owns
# that champion or their power. The selection and access gates remain separate.
ICONS = {
    "rt_elite_army": ("JarvanIV", "E"),
    "rt_elite_officer_schools": ("JarvanIV", "P"),
    "rt_elite_drilled_formations": ("Garen", "E"),
    "rt_elite_champion_vanguard": ("Leona", "E"),
    "rt_elite_decisive_strikes": ("Fiora", "R"),
    "rt_elite_relentless_pursuit": ("Sivir", "R"),
    "rt_elite_fortified_lines": ("Braum", "E"),
    "rt_elite_layered_defense": ("Garen", "W"),
    "rt_elite_unbreakable_ranks": ("Sion", "W"),
    "rt_elite_veteran_cadres": ("Garen", "P"),
    "rt_elite_special_detachments": ("Fiora", "Q"),
    "rt_elite_legendary_companies": ("Riven", "R"),
    "rt_elite_combined_arms": ("JarvanIV", "Q"),
    "rt_elite_integrated_command": ("JarvanIV", "R"),
    "rt_grand_army": ("Kled", "R"),
    "rt_grand_levy_system": ("Sivir", "P"),
    "rt_grand_mass_mobilization": ("Azir", "W"),
    "rt_grand_human_tide": ("Sion", "R"),
    "rt_grand_war_drums": ("Tryndamere", "P"),
    "rt_grand_overwhelming_numbers": ("Darius", "E"),
    "rt_grand_defense_in_depth": ("Braum", "W"),
    "rt_grand_hold_every_village": ("Ivern", "W"),
    "rt_grand_scorched_retreat": ("Gangplank", "E"),
    "rt_grand_endless_reserves": ("Sion", "P"),
    "rt_grand_field_artillery_parks": ("Gangplank", "R"),
    "rt_grand_massed_barrages": ("MissFortune", "R"),
    "rt_grand_militia_traditions": ("Teemo", "P"),
    "rt_grand_peoples_host": ("Tryndamere", "R"),
    "rt_hextech_warfare": ("Viktor", "P"),
    "rt_hextech_crystal_engines": ("Jayce", "P"),
    "rt_hextech_field_workshops": ("Heimerdinger", "R"),
    "rt_hextech_spearhead": ("Camille", "E"),
    "rt_hextech_rapid_exploitation": ("Ekko", "E"),
    "rt_hextech_deep_strike": ("Camille", "R"),
    "rt_hextech_firepower": ("Jinx", "Q"),
    "rt_hextech_calibrated_ordnance": ("Jayce", "Q"),
    "rt_hextech_suppressive_volleys": ("Jinx", "R"),
    "rt_hextech_combined_engineering": ("Orianna", "P"),
    "rt_hextech_mechanized_assault": ("Urgot", "W"),
    "rt_hextech_hexdrive_mobility": ("Zeri", "E"),
    "rt_hextech_sentinel_lines": ("Heimerdinger", "Q"),
    "rt_hextech_warden_networks": ("Camille", "P"),
    "rt_arcane_cadres": ("Ryze", "P"),
    "rt_arcane_battlemage_training": ("Karma", "P"),
    "rt_arcane_runic_wards": ("Lux", "W"),
    "rt_arcane_spellfire_barrages": ("Lux", "R"),
    "rt_arcane_elemental_breaches": ("Taliyah", "W"),
    "rt_arcane_mage_spearheads": ("Qiyana", "Q"),
    "rt_arcane_warding_circles": ("Shen", "W"),
    "rt_arcane_scrying_networks": ("Ashe", "E"),
    "rt_arcane_healing_rites": ("Soraka", "R"),
    "rt_arcane_cabal_command": ("Karma", "R"),
    "rt_arcane_storm_callers": ("Janna", "Q"),
    "rt_arcane_cataclysm_rites": ("Syndra", "R"),
    "rt_arcane_spirit_pacts": ("Ivern", "P"),
    "rt_arcane_ascendant_magi": ("Ryze", "R"),
    "rt_void_swarm": ("Malzahar", "W"),
    "rt_void_hive_instinct": ("Belveth", "P"),
    "rt_void_endless_brood": ("Belveth", "R"),
    "rt_void_devouring_tide": ("Chogath", "R"),
    "rt_void_burrowing_assault": ("RekSai", "W"),
    "rt_void_feeding_frenzy": ("Khazix", "Q"),
    "rt_void_living_bulwarks": ("Malzahar", "P"),
    "rt_void_carapace_hardening": ("Kassadin", "P"),
    "rt_void_rift_entrenchment": ("Velkoz", "W"),
    "rt_void_hive_mind": ("Malzahar", "R"),
    "rt_void_heralds_of_ruin": ("KogMaw", "R"),
    "rt_void_unmaking": ("Velkoz", "R"),
    "rt_void_terror_of_the_abyss": ("Khazix", "P"),
    "rt_void_inexhaustible": ("Chogath", "P"),
}

# Item art is appropriate where the object communicates the field practice more
# clearly than a champion portrait or spell. These are visual references only.
ITEM_ICONS = {
    "rt_grand_war_drums": "2065",              # Shurelya's Battlesong
    "rt_hextech_crystal_engines": "3152",      # Hextech Rocketbelt
    "rt_arcane_runic_wards": "3102",          # Banshee's Veil
    "rt_arcane_healing_rites": "3107",        # Redemption
    "rt_void_carapace_hardening": "6665",    # Jak'Sho, The Protean
}


def get(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()


def main() -> None:
    gfx = GFX.read_text(encoding="utf-8-sig")
    sprite_ids = set(re.findall(r'name = "GFX_(rt_\w+)_medium"', gfx))
    if sprite_ids != set(ICONS):
        raise SystemExit(f"Sprite map mismatch: missing={sprite_ids-set(ICONS)}, extra={set(ICONS)-sprite_ids}")
    OUT.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    metadata = {}
    for champion in sorted({champ for champ, _ in ICONS.values()}):
        metadata[champion] = json.loads(get(f"{CDN}/data/en_US/champion/{champion}.json"))["data"][champion]
    item_data = json.loads(get(f"{CDN}/data/en_US/item.json"))["data"]

    rows = []
    sheet = Image.new("RGB", (7 * 148, 10 * 102), "#16232b")
    draw = ImageDraw.Draw(sheet)
    for index, (tech, (champ, slot)) in enumerate(ICONS.items()):
        if tech in ITEM_ICONS:
            item_id = ITEM_ICONS[tech]
            filename = item_data[item_id]["image"]["full"]
            label = f"Item: {item_data[item_id]['name']}"
            url = f"{CDN}/img/item/{filename}"
        else:
            data = metadata[champ]
            ability = data["passive"] if slot == "P" else data["spells"]["QWER".index(slot)]
            filename = ability["image"]["full"]
            kind = "passive" if slot == "P" else "spell"
            label = f"{champ} {slot}: {ability['name']}"
            url = f"{CDN}/img/{kind}/{filename}"
        source = CACHE / filename
        if not source.is_file():
            source.write_bytes(get(url))
        with Image.open(source) as raw:
            im = raw.convert("RGBA").resize((64, 64), Image.Resampling.LANCZOS)
        png = CACHE / f"{tech}.png"
        im.save(png)
        dds = OUT / f"{tech}.dds"
        subprocess.run([
            "magick", str(png), "-define", "dds:compression=dxt5",
            str(dds),
        ], check=True, capture_output=True)
        header = dds.read_bytes()[:128]
        if header[:4] != b"DDS " or int.from_bytes(header[12:16], "little") != 64 or int.from_bytes(header[16:20], "little") != 64 or header[84:88] != b"DXT5":
            raise SystemExit(f"Bad DDS: {dds}")
        pattern = rf'(name = "GFX_{tech}_medium"\s+texturefile = ")[^"]+("\s*\}})'
        gfx, count = re.subn(pattern, rf'\g<1>gfx/interface/doctrines/icons/{tech}.dds\g<2>', gfx)
        if count != 1:
            raise SystemExit(f"Could not update binding for {tech}: {count}")
        x, y = (index % 7) * 148, (index // 7) * 102
        sheet.paste(im.convert("RGB"), (x + 42, y + 3))
        draw.text((x + 3, y + 69), tech.removeprefix("rt_")[:24], fill="white")
        rows.append(f"| `{tech}` | {label} | [Riot PNG]({url}) | `{dds.relative_to(ROOT).as_posix()}` |")
    # Preserve the existing GFX file's CRLF layout without introducing a BOM.
    GFX.write_bytes(gfx.encode("utf-8"))
    sheet.save(CACHE / "doctrine-contact-sheet.png")
    REGISTER.write_text(
        "# Runeterra doctrine icon register\n\n"
        f"Built from Riot Games Data Dragon {VERSION} champion passive, ability, and item images on 2 December 2026. "
        "The League image is a visual metaphor for the node's production effect; it does not grant that "
        "champion, power, or technology to a country. See [the effect inventory](Runeterra%20Doctrine%20Effect%20Inventory.md) "
        "for every actual modifier and tactic unlock. This is a development art pass; distribution rights require review "
        "before release. The native HOI4 research screen still requires an in-game visual check.\n\n"
        "All outputs are 64×64 DXT5 DDS. Source PNGs and a contact sheet are kept outside the mod at "
        f"`{CACHE.as_posix()}`. Rebuild with `python -B tools/build_rt_doctrine_icons.py`. "
        "[Riot's Data Dragon documentation](https://developer.riotgames.com/docs/lol#data-dragon).\n\n"
        "| Technology ID | Champion ability, passive, or item | Source | Mod texture |\n"
        "| --- | --- | --- | --- |\n" + "\n".join(rows) + "\n",
        encoding="utf-8",
    )
    print(f"Built {len(rows)} DDS icons; contact sheet: {CACHE / 'doctrine-contact-sheet.png'}")


if __name__ == "__main__":
    main()
