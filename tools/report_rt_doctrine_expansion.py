"""Write exact effect and League-art registers for the new doctrine research."""

from __future__ import annotations

import json
from pathlib import Path

import build_rt_doctrine_expansion as army
import build_rt_doctrine_specializations as specialist

ROOT = Path(__file__).resolve().parents[1]
EFFECTS = ROOT / "documentation/Runeterra Doctrine Expansion Effect Inventory.md"
ICONS = ROOT / "documentation/Runeterra Doctrine Expansion Icon Register.md"


def icon_source(champion: str, slot: str) -> tuple[str, str]:
    cache = army.CACHE / f"champion-{champion}.json"
    data = json.loads(cache.read_text(encoding="utf-8"))["data"][champion]
    ability = data["passive"] if slot == "P" else data["spells"]["QWER".index(slot)]
    kind = "passive" if slot == "P" else "spell"
    filename = ability["image"]["full"]
    return f"{champion} {slot}: {ability['name']}", f"{army.CDN}/img/{kind}/{filename}"


def main() -> None:
    effects = [
        "# Runeterra doctrine expansion effect inventory",
        "",
        "Production values generated from the seven army-method roots and three specialization panels on 2 December 2026. A factor of `0.05` means 5%. These are static script values, not verified in-game or balance-approved. The original 70 nodes are listed in [the original inventory](Runeterra%20Doctrine%20Effect%20Inventory.md). The new research does not unlock robot, hybrid, Hextech, Chemtech or Shimmer battalions; it modifies the shown unit categories after the country gate and research are satisfied.",
        "",
        "## Generic army methods",
        "",
        "| Technology ID | Name | Actual effect |",
        "| --- | --- | --- |",
    ]
    icons = [
        "# Runeterra doctrine expansion icon register", "",
        "The new icons use League champion passive or ability art from Riot Data Dragon 16.23.1. These are visual metaphors, not a claim that the pictured champion serves the researching country. Source PNGs remain in the local diagnostic cache; only 64×64 DXT5 DDS files enter the mod. Distribution suitability and native display remain unverified. Rebuild with `python -B tools/build_rt_doctrine_expansion.py` and `python -B tools/build_rt_doctrine_specializations.py`. [Riot Data Dragon documentation](https://developer.riotgames.com/docs/lol#data-dragon).", "",
        "| Technology ID | League source | Mod texture |",
        "| --- | --- | --- |",
    ]
    for root, value in army.ROOTS.items():
        for index, (suffix, name, effect, _) in enumerate(army.parse_nodes(value["nodes"])):
            ident = f"rt_{root}_{suffix}"
            effects.append(f"| `{ident}` | {name} | `{effect}` |")
            champion, slot = value["champions"][index // 5], "PQWER"[index % 5]
            label, url = icon_source(champion, slot)
            icons.append(f"| `{ident}` | [{label}]({url}) | `gfx/interface/doctrines/icons/{ident}.dds` |")
    effects += ["", "## Field specializations, signature arms and operational schools", "",
                "| Technology ID | Name | Access gate | Actual effect |",
                "| --- | --- | --- | --- |"]
    for panel, (raw, _, _) in specialist.PANELS.items():
        for ident, name, _, effect, _, _, _, icon in specialist.rows(raw):
            gate = next((trigger for prefix, trigger in specialist.ACCESS.items() if ident.startswith(prefix)), "Any country")
            effects.append(f"| `{ident}` | {name} | `{gate}` | `{effect}` |")
            champion, slot = icon.split(":")
            label, url = icon_source(champion, slot)
            icons.append(f"| `{ident}` | [{label}]({url}) | `gfx/interface/doctrines/icons/{ident}.dds` |")
    EFFECTS.write_text("\n".join(effects) + "\n", encoding="utf-8")
    ICONS.write_text("\n".join(icons) + "\n", encoding="utf-8")
    print(f"Wrote {len(icons)-6} icon rows and effect tables")


if __name__ == "__main__":
    main()
