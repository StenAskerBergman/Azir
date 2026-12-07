"""Source-contract checks for Shakkal; these do not replace HOI4 gameplay tests."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from PIL import Image
from validate_hoi4_mod import load_localization, matching_brace, nested_block, parse_focuses, strip_comments

ROOT = Path(__file__).resolve().parents[1]


def read(path: str) -> str:
    return strip_comments((ROOT / path).read_text(encoding="utf-8-sig"))


def block(text: str, key: str) -> str:
    match = re.search(r"\b" + re.escape(key) + r"\s*=\s*\{", text)
    assert match, f"Missing block: {key}"
    opening = text.index("{", match.start())
    closing = matching_brace(text, opening)
    assert closing is not None, f"Unclosed block: {key}"
    return text[opening + 1 : closing]


def main() -> None:
    focuses = parse_focuses(ROOT / "common/national_focus/shakkal_focus.txt")
    shared = parse_focuses(ROOT / "common/national_focus/raider_focus_shared.txt")
    all_focuses = focuses + shared
    by_id = {f.focus_id: f for f in all_focuses}
    assert len(focuses) == 65 and len(shared) == 16
    assert len(by_id) == 81
    localizations, _ = load_localization(ROOT)
    for focus in all_focuses:
        for key in [focus.focus_id, focus.focus_id + "_desc"]:
            assert key in localizations, key
        assert focus.completion_reward and focus.completion_reward.strip(), focus.focus_id
        for reference in re.findall(r"\bfocus\s*=\s*(\w+)", focus.body):
            assert reference in by_id, (focus.focus_id, reference)
    tree = read("common/national_focus/shakkal_focus.txt")
    assert matching_brace(tree, tree.index("{")) == tree.rfind("}")
    selectors = re.findall(r"shared_focus\s*=\s*(RAI_\w+)", tree)
    assert Counter(selectors) == Counter(f.focus_id for f in shared)
    assert "SHK_homeland_watch" in by_id["SHK_our_lands"].completion_reward
    assert "SHK_reclaimed_our_lands" not in by_id["SHK_our_lands"].completion_reward

    # Resolve every country-owned sprite used by the focus/event/portrait pipeline.
    sprites: dict[str, list[str]] = {}
    for path in (ROOT / "interface").rglob("*.gfx"):
        text = strip_comments(path.read_text(encoding="utf-8-sig", errors="replace"))
        for match in re.finditer(r"\bspriteType\s*=\s*\{", text, re.I):
            opening = text.index("{", match.start())
            closing = matching_brace(text, opening)
            if closing is None:
                continue
            body = text[opening:closing]
            name = re.search(r'\bname\s*=\s*"([^"\n]+)"', body)
            texture = re.search(r'\btexturefile\s*=\s*"([^"\n]+)"', body, re.I)
            if name and texture:
                sprites.setdefault(name[1], []).append(texture[1])
    for focus in all_focuses:
        icon = re.search(r"\bicon\s*=\s*(\w+)", focus.body)[1]
        assert icon.startswith("GFX_SHK_"), (focus.focus_id, icon)
        assert len(sprites.get(icon, [])) == 1, (icon, sprites.get(icon))
        assert (ROOT / sprites[icon][0]).exists(), icon
    for key, textures in sprites.items():
        if key.startswith(("GFX_SHK_", "GFX_idea_SHK_", "GFX_faction_logo_SHK")):
            assert len(textures) == 1, key
            assert (ROOT / textures[0]).exists(), (key, textures)

    effects = read("common/scripted_effects/SHK_raids.txt")
    decisions = read("common/decisions/SHK_campaign.txt")
    triggers = read("common/scripted_triggers/SHK_raids.txt")
    for resource in ["steel", "tungsten", "rubber", "aluminium", "chromium", "oil", "coal"]:
        decision = block(decisions, "SHK_raid_" + resource)
        assert "SHK_can_prepare_raid = yes" in decision
        assert "days_remove = 21" in decision
        assert "cancel_effect" in decision and "add_manpower = 100" in decision
        haul = block(effects, "SHK_take_" + resource + "_haul")
        changes = re.findall(r"add_resource\s*=\s*\{([^}]+)\}", haul)
        assert len(changes) == 4, resource
        amounts = []
        for change in changes:
            assert f"type = {resource}" in change and "days = 60" in change
            amounts.append(int(re.search(r"amount\s*=\s*(-?\d+)", change)[1]))
        assert amounts == [-4, 4, -2, 2], (resource, amounts)
        assert "random_owned_controlled_state" in haul
        assert "amount > 3" in haul and "ROOT = { capital_scope" in haul
        resolution = block(effects, "SHK_resolve_" + resource + "_raid")
        assert "SHK_valid_raid_target = yes" in resolution and "amount > 1" in resolution
        assert "SHK_caravans_guarded" in resolution and "SHK_failed_raid = yes" in resolution
        assert "add_manpower = 100 add_political_power = 20" in resolution
    target = block(triggers, "SHK_valid_raid_target")
    assert "is_neighbor_of = ROOT" in target and "NOT = { is_in_faction_with = ROOT }" in target
    assert "SHK_raid_pending" in block(triggers, "SHK_can_prepare_raid")
    assert "days = 90" in block(effects, "SHK_prepare_material_raid")
    for key in ["SHK_successful_raid", "SHK_failed_raid"]:
        assert "days = 120" in block(effects, key)

    events = read("events/SHK_campaign.txt")
    event_ids = re.findall(r"country_event\s*=\s*\{\s*id\s*=\s*(SHK_campaign\.\d+)\s+title\s*=", events)
    assert len(event_ids) == len(set(event_ids)) == 14
    for event_id in event_ids:
        assert event_id + ".t" in localizations and event_id + ".d" in localizations
    for reference in re.findall(r"country_event\s*=\s*\{\s*id\s*=\s*(SHK_campaign\.\d+)", tree + effects + decisions):
        assert reference in event_ids, reference
    assert "add_to_faction = ROOT" in events
    assert "SHK_campaign.110.b" in events and "NOT = { tag = VOI }" in triggers
    for picture in re.findall(r"\bpicture\s*=\s*(GFX_SHK_\w+)", events):
        assert len(sprites.get(picture, [])) == 1, picture

    for state_id in [124, 125, 126, 127, 128, 129, 137, 142, 312]:
        definitions = []
        for path in (ROOT / "history/states").rglob("*.txt"):
            text = strip_comments(path.read_text(encoding="utf-8-sig", errors="replace"))
            if re.search(r"\bid\s*=\s*" + str(state_id) + r"\b", text):
                definitions.append(path)
        assert len(definitions) == 1, (state_id, definitions)

    # Filename aliases must also suppress older apostrophe-named dependency files.
    effective = {}
    for layer in [Path("E:/SteamLibrary/steamapps/workshop/content/394360/3032467701"), Path("E:/SteamLibrary/steamapps/workshop/content/394360/3297129305"), ROOT]:
        for path in (layer / "history/states").rglob("*.txt"):
            effective[str(path.relative_to(layer)).lower()] = path
    affected = Counter()
    for path in effective.values():
        text = strip_comments(path.read_text(encoding="utf-8-sig", errors="replace"))
        match = re.search(r"\bid\s*=\s*(\d+)", text)
        if match and int(match[1]) in [124, 125, 126, 127, 128, 129, 137, 142, 312]:
            affected[int(match[1])] += 1
    assert affected == Counter({i: 1 for i in [124, 125, 126, 127, 128, 129, 137, 142, 312]}), affected
    assert len(sprites.get("GFX_faction_logo_SHK_miniature", [])) == 1

    manifest = json.loads((ROOT / "documentation/Shakkal - Runtime Art Manifest.json").read_text())
    for item in manifest:
        path = ROOT / item["path"]
        assert Image.open(path).size == tuple(item["size"]), path
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"], path
    print(f"PASS: 81 focuses, 7 balanced timed resource raids, 14 events, diplomacy and {len(manifest)} runtime textures.")
    print("Source checks only; native rendering, decisions, timers, save/reload and multiplayer remain user-run.")


if __name__ == "__main__":
    main()
