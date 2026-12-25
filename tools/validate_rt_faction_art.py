"""Verify the Delta art inventory, scripted adviser routing and live portrait bindings."""
from collections import Counter
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[1]


# Original Delta manifest and approved pre-expansion adviser contracts.
DELTA_SETS = ['ARB', 'AVA', 'BLG', 'BLH', 'BLI', 'BND', 'CQI', 'DEM', 'FRC', 'FRO', 'HAR', 'HLD', 'ICA', 'ION', 'IXT', 'KLS', 'KUM', 'MAR', 'MRE', 'MUD', 'NOC', 'NOX', 'PLT', 'PLY', 'RIJ', 'SHI', 'SHU', 'SKA', 'STO', 'TAR', 'TGC', 'TOK', 'TRB', 'TRL', 'URS', 'VAR', 'VOI', 'WIN', 'ZAU']
TEMPLATE_HASHES = {'rt_portrait_roll_1': 'b03cd2192afdc944688462599bcd5b720e40c8dae448bad4f54d077f2f8379bc', 'rt_portrait_roll_2': '2bf80b11fd5b5d76568c5768a0fc6a70e29ed974d84d8d5c34115dc789976b1b', 'rt_portrait_roll_3': '8dd07a3856ebd971d4488fb9e8557fd9adc88a278734dc29f2b9002e3bf897aa', 'rt_portrait_roll_4': '3ef0ac87bce563b5b576c25e7d5a262f60db3a83e0fa0d105466226e816ce6b0', 'rt_portrait_roll_5': '094eb823784ed458f7f22b97952608b0f5f8f43bfa6b74be1758821b27dfb587'}
ROUTES = {'ARB': {'1': ['ARB', None],
         '2': ['ARB', None],
         '3': ['ARB', None],
         '4': ['ARB', None],
         '5': ['ARB', 'ARB']},
 'AUR': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'AVA': {'1': ['AVA', None],
         '2': ['AVA', None],
         '3': ['AVA', None],
         '4': ['AVA', None],
         '5': ['AVA', 'AVA']},
 'BHL': {'1': ['ION', None],
         '2': ['ION', None],
         '3': ['ION', None],
         '4': ['ION', None],
         '5': ['ION', 'ION']},
 'BLG': {'1': ['BLG', None],
         '2': ['BLG', None],
         '3': ['BLG', None],
         '4': ['BLG', None],
         '5': ['BLG', 'BLG']},
 'BLH': {'1': ['BLH', None],
         '2': ['BLH', None],
         '3': ['BLH', None],
         '4': ['BLH', None],
         '5': ['BLH', 'BLH']},
 'BLI': {'1': ['BLI', None],
         '2': ['BLI', None],
         '3': ['BLI', None],
         '4': ['BLI', None],
         '5': ['BLI', 'BLI']},
 'BLZ': {'1': ['NOX', None],
         '2': ['NOX', None],
         '3': ['NOX', None],
         '4': ['NOX', None],
         '5': ['NOX', 'COL']},
 'CQI': {'1': ['CQI', None],
         '2': ['CQI', None],
         '3': ['CQI', None],
         '4': ['CQI', None],
         '5': ['CQI', 'CQI']},
 'CRY': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'DEL': {'1': ['NOX', None],
         '2': ['NOX', None],
         '3': ['NOX', None],
         '4': ['NOX', None],
         '5': ['NOX', 'NOX']},
 'DEM': {'1': ['DEM', None],
         '2': ['DEM', None],
         '3': ['DEM', None],
         '4': ['DEM', None],
         '5': ['DEM', 'DEM']},
 'FRO': {'1': ['FRC', None],
         '2': ['FRC', None],
         '3': ['FRC', None],
         '4': ['FRC', None],
         '5': ['FRC', 'FRO']},
 'GES': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'GSD': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'GWS': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'HAR': {'1': ['HAR', None],
         '2': ['HAR', None],
         '3': ['HAR', None],
         '4': ['HAR', None],
         '5': ['HAR', 'HAR']},
 'HJO': {'1': ['ION', None],
         '2': ['ION', None],
         '3': ['ION', None],
         '4': ['ION', None],
         '5': ['ION', 'ION']},
 'HLD': {'1': ['HLD', None],
         '2': ['HLD', None],
         '3': ['HLD', None],
         '4': ['HLD', None],
         '5': ['HLD', 'HLD']},
 'ICA': {'1': ['ICA', None],
         '2': ['ICA', None],
         '3': ['ICA', None],
         '4': ['ICA', None],
         '5': ['ICA', 'ICA']},
 'ION': {'1': ['ION', None],
         '2': ['ION', None],
         '3': ['ION', None],
         '4': ['ION', None],
         '5': ['ION', 'ION']},
 'IXT': {'1': ['IXT', None],
         '2': ['IXT', None],
         '3': ['IXT', None],
         '4': ['IXT', None],
         '5': ['IXT', 'IXT']},
 'JKL': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'KAL': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'KLS': {'1': ['KLS', None],
         '2': ['KLS', None],
         '3': ['KLS', None],
         '4': ['KLS', None],
         '5': ['KLS', 'KLS']},
 'KUM': {'1': ['KUM', None],
         '2': ['KUM', None],
         '3': ['KUM', None],
         '4': ['KUM', None],
         '5': ['KUM', 'KUM']},
 'MAR': {'1': ['MAR', None],
         '2': ['MAR', None],
         '3': ['MAR', None],
         '4': ['MAR', None],
         '5': ['MAR', 'MAR']},
 'MRE': {'1': ['MRE', None],
         '2': ['MRE', None],
         '3': ['MRE', None],
         '4': ['MRE', None],
         '5': ['MRE', 'MRE']},
 'MUD': {'1': ['MUD', None],
         '2': ['MUD', None],
         '3': ['MUD', None],
         '4': ['MUD', None],
         '5': ['MUD', 'MUD']},
 'NAS': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'NAZ': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'NIO': {'1': ['NOX', None],
         '2': ['NOX', None],
         '3': ['NOX', None],
         '4': ['NOX', None],
         '5': ['NOX', 'NOX']},
 'NOC': {'1': ['NOC', None],
         '2': ['NOC', None],
         '3': ['NOC', None],
         '4': ['NOC', None],
         '5': ['NOC', 'NOC']},
 'NOX': {'1': ['NOX', None],
         '2': ['NOX', None],
         '3': ['NOX', None],
         '4': ['NOX', None],
         '5': ['NOX', 'NOX']},
 'PLT': {'1': ['PLT', None],
         '2': ['PLT', None],
         '3': ['PLT', None],
         '4': ['PLT', None],
         '5': ['PLT', 'PLT']},
 'PLY': {'1': ['PLY', None],
         '2': ['PLY', None],
         '3': ['PLY', None],
         '4': ['PLY', None],
         '5': ['PLY', 'PLY']},
 'RAI': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'RIJ': {'1': ['RIJ', None],
         '2': ['RIJ', None],
         '3': ['RIJ', None],
         '4': ['RIJ', None],
         '5': ['RIJ', 'RIJ']},
 'SHI': {'1': ['SHI', None],
         '2': ['SHI', None],
         '3': ['SHI', None],
         '4': ['SHI', None],
         '5': ['SHI', 'SHI']},
 'SHK': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'SHU': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'SKA': {'1': ['SKA', None],
         '2': ['SKA', None],
         '3': ['SKA', None],
         '4': ['SKA', None],
         '5': ['SKA', 'SKA']},
 'STO': {'1': ['STO', None],
         '2': ['STO', None],
         '3': ['STO', None],
         '4': ['STO', None],
         '5': ['STO', 'STO']},
 'SXN': {'1': ['ION', None],
         '2': ['ION', None],
         '3': ['ION', None],
         '4': ['ION', None],
         '5': ['ION', 'ION']},
 'TAR': {'1': ['TAR', None],
         '2': ['TAR', None],
         '3': ['TAR', None],
         '4': ['TAR', None],
         '5': ['TAR', 'TAR']},
 'TGC': {'1': ['TGC', None],
         '2': ['TGC', None],
         '3': ['TGC', None],
         '4': ['TGC', None],
         '5': ['TGC', 'TGC']},
 'TOK': {'1': ['TOK', None],
         '2': ['TOK', None],
         '3': ['TOK', None],
         '4': ['TOK', None],
         '5': ['TOK', 'TOK']},
 'TRB': {'1': ['TRB', None],
         '2': ['TRB', None],
         '3': ['TRB', None],
         '4': ['TRB', None],
         '5': ['TRB', 'TRB']},
 'TRS': {'1': ['NOX', None],
         '2': ['NOX', None],
         '3': ['NOX', None],
         '4': ['NOX', None],
         '5': ['NOX', 'COL']},
 'URS': {'1': ['URS', None],
         '2': ['URS', None],
         '3': ['URS', None],
         '4': ['URS', None],
         '5': ['URS', 'URS']},
 'UZR': {'1': ['NOX', None],
         '2': ['NOX', None],
         '3': ['NOX', None],
         '4': ['NOX', None],
         '5': ['NOX', 'COL']},
 'VAR': {'1': ['VAR', None],
         '2': ['VAR', None],
         '3': ['VAR', None],
         '4': ['VAR', None],
         '5': ['VAR', 'VAR']},
 'VOI': {'1': ['VOI', None],
         '2': ['VOI', None],
         '3': ['VOI', None],
         '4': ['VOI', None],
         '5': ['VOI', 'VOI']},
 'WAR': {'1': ['NOX', None],
         '2': ['NOX', None],
         '3': ['NOX', None],
         '4': ['NOX', None],
         '5': ['NOX', 'NOX']},
 'WIN': {'1': ['WIN', None],
         '2': ['WIN', None],
         '3': ['WIN', None],
         '4': ['WIN', None],
         '5': ['WIN', 'WIN']},
 'WRL': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'XER': {'1': ['SHU', None],
         '2': ['SHU', None],
         '3': ['SHU', None],
         '4': ['SHU', None],
         '5': ['SHU', 'SHU']},
 'ZAU': {'1': ['ZAU', None],
         '2': ['ZAU', None],
         '3': ['ZAU', None],
         '4': ['ZAU', None],
         '5': ['ZAU', 'ZAU']},
 'ZHY': {'1': ['ION', None],
         '2': ['ION', None],
         '3': ['ION', None],
         '4': ['ION', None],
         '5': ['ION', 'ION']}}

def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


COMMAND_GROUPS = {'ARB': 'wood', 'BLH': 'wood', 'NOC': 'wood', 'HLD': 'keep', 'STO': 'keep', 'KLS': 'keep', 'HAR': 'port', 'MUD': 'port', 'PLY': 'port', 'RIJ': 'port', 'CQI': 'port', 'TOK': 'steppe', 'VAR': 'steppe', 'TGC': 'steppe', 'SKA': 'sea', 'KUM': 'ixt', 'TRB': 'dem'}
NORTHERN_GROUPS = {'ava': 'EBT STP MGT SWF', 'win': 'NBC RSW BKT STT', 'fro': 'ICV ICC DAV FOC', 'nom': 'NTA', 'sea': 'VLR LFR', 'frt': 'FRT', 'yet': 'YET'}
DIRECT_COMMAND = {'DEM': ['dem_01', 'dem_02', 'dem_03', 'dem_04', 'dem_05', 'dem_06'], 'MRE': ['mre_03', 'mre_04', 'mre_05', 'mre_06'], 'NOX_restored_staff': ['nox_11', 'nox_12', 'nox_13'], 'IXT_advisors': ['ixt_11']}


def check():
    from check_champion_formation_links import direct_blocks, strip_comments
    from validate_rt_research_tabs import LAYERS
    # Same-path files overlay earlier layers; parse every effective registration.
    effective = {}
    for layer in LAYERS:
        for path in (layer / "interface").rglob("*.gfx"):
            effective[path.relative_to(layer)] = (layer, path)
    # Preserve the original two-authority uniqueness contract independently of overlays.
    original_keys = []
    for authority in ("interface/rt_faction_art.gfx", "interface/ideologies_customicons.gfx"):
        original_keys.extend(re.findall(r'\bname\s*=\s*"(GFX_\w+)"', read(authority)))
    assert len(original_keys) == len(set(original_keys)), "duplicate original sprite registration"
    shaders = {}
    binding_layers = {}
    for layer, path in sorted(effective.values(), key=lambda item: (LAYERS.index(item[0]), str(item[1]))):
        for _, container in direct_blocks(strip_comments(path.read_text(encoding="utf-8-sig"))):
            for _, body in direct_blocks(container):
                name = re.search(r'\bname\s*=\s*"GFX_(\w+)"', body)
                texture = re.search(r'\btexturefile\s*=\s*"([^"\n]+)"', body, re.I)
                if name and texture:
                    key = name[1]
                    if key in shaders and binding_layers[key] == layer and ("rt_factions" in texture[1] or "rt_factions" in shaders[key]):
                        assert shaders[key] == texture[1], (key, "conflicting faction sprite binding")
                    shaders[key] = texture[1]
                    binding_layers[key] = layer
    files = list((ROOT / "gfx/interface/ideas/rt_factions").glob("*.dds"))
    sets = Counter()
    delta = {f"{group}_{index}" for group in DELTA_SETS for index in range(1, 11)}
    assert delta <= {path.stem for path in files}, "missing original Delta asset"
    extras = []
    for file in files:
        data = file.read_bytes()
        relative = file.relative_to(ROOT).as_posix()
        assert data[:4] == b"DDS ", file
        if relative not in shaders.values():
            # Original political tiles may be superseded by an authored ideology icon.
            assert file.stem == "pol_arcanum", (file, "unregistered faction art")
            replacement = shaders.get("ideology_" + file.stem[4:])
            assert replacement == "gfx/interface/ideologies/mages_arcanum.dds", (file, "missing current ideology binding")
            candidates = [layer / replacement for layer in reversed(LAYERS)]
            replacement_file = next((p for p in candidates if p.is_file()), None)
            assert replacement_file, replacement
            replacement_data = replacement_file.read_bytes()
            assert replacement_data[:4] == b"DDS " and struct.unpack_from("<II", replacement_data, 12) == (68, 66), replacement
            assert len(replacement_data) == 128 + 66*68*4, replacement
            assert min(replacement_data[131::4]) < 10 and max(replacement_data[131::4]) > 240, replacement

        h, w = struct.unpack_from("<II", data, 12)
        expected = (60, 68)
        if file.stem.startswith("portrait_"):
            expected = (156, 210)
        elif file.stem.startswith("pol_"):
            expected = (66, 68)
        elif file.stem in delta:
            sets[file.stem.rsplit("_", 1)[0]] += 1
        else:
            # Additional authored adviser/idea icons share the small-portrait schema.
            extras.append(file.stem)
        assert (w, h) == expected and len(data) == 128 + w*h*4, file
        alpha = data[131::4]
        assert min(alpha) < 10 and max(alpha) > 240, file
    consumers = "\n".join(path.read_text(encoding="utf-8-sig")
                          for folder in ("common/ideas", "common/characters")
                          for path in (ROOT / folder).glob("*.txt"))
    for stem in extras:
        relative = "gfx/interface/ideas/rt_factions/" + stem + ".dds"
        names = [name for name, path in shaders.items() if path == relative]
        assert names and any(re.search(r"\bGFX_" + re.escape(name) + r"\b", consumers) or (name.startswith("idea_") and re.search(r"\bpicture\s*=\s*" + re.escape(name[5:]) + r"\b", consumers)) for name in names), (stem, "missing actual consumer")
    assert set(sets) == set(DELTA_SETS) and set(sets.values()) == {10}
    for path in shaders.values():
        if "rt_factions" in path:
            assert (ROOT / path).is_file(), path

    politics = read("common/ideologies/000_runeterra-azir-00_ideologies.txt")
    groups = re.findall(r"^\t(\w+)\s*=\s*\{", politics, re.M)
    types = re.findall(r"^\t\t\t(\w+)\s*=\s*\{", politics, re.M)
    for name in [g + "_group" for g in groups] + types:
        if name != "hidden_modifier":
            assert "ideology_" + name in shaders, name

    history = read("history/general/generic_advisors.txt")
    script = read("common/scripted_effects/rt_faction_portraits.txt")
    import hashlib
    def normalized(text):
        return re.sub(r'"(?:\\.|[^"\\])*"|\s+', lambda m: m[0] if m[0].startswith('"') else '', strip_comments(text))
    for text in (history, script):
        code = strip_comments(text)
        assert code.count("{") == code.count("}")
    effect_entries = list(direct_blocks(script))
    definitions = dict(effect_entries)
    assert len(effect_entries) == len(definitions), "duplicate concrete effect"
    assert len(definitions) == 181
    assert "$CIVIL$" not in script and "$ARMY$" not in script
    routings = {}
    calls = set()
    for line in history.splitlines():
        if "rt_portrait_roll_" not in line:
            continue
        match = re.search(r"(rt_portrait_roll_([1-5])_[a-z_]+)\s*=\s*yes", line)
        assert match, ("invalid concrete portrait call", line)
        name, roll = match.groups()
        assert name in definitions, name
        calls.add(name)
        tags = re.findall(r"original_tag = (\w+)", line)
        assert tags, line
        for tag in tags:
            assert tag in ROUTES and roll in ROUTES[tag], (tag, roll)
            civil, army = ROUTES[tag][roll]
            expected_name = "rt_portrait_roll_" + roll + "_" + civil.lower()
            if army and army != civil:
                expected_name += "_" + army.lower()
            assert name == expected_name, (tag, roll, name)
            entries = routings.setdefault(tag, {})
            assert roll not in entries, (tag, roll, "duplicate routing")
            entries[roll] = name
            body = definitions[name]
            # Validate the ten role-specific cards, then restore the historical
            # indices solely for the existing gameplay payload hash.
            if roll == "5":
                group = COMMAND_GROUPS.get(army, army.lower())
                original = civil if army == "COL" else army
                military = body.split("# generic army chiefs")[1].split("# generic theorists")[0]
                cards = re.findall(r"small = GFX_idea_rt_command_(\w+)", military)
                assert cards == [f"{group}_{i:02}" for i in range(1, 11)], tag
                for card, old in zip(cards, (3, 1, 5, 4, 7, 6, 3, 2, 5, 4)):
                    body = body.replace("GFX_idea_rt_command_" + card, f"GFX_idea_rt_face_{original}_{old}")
                army = original
            template = body.replace("GFX_idea_rt_face_" + civil + "_", "GFX_idea_rt_face_$CIVIL$_")
            # For roll 5, distinct army pool identifiers follow their authored routing.
            if army and army != civil:
                template = template.replace("GFX_idea_rt_face_" + army + "_", "GFX_idea_rt_face_$ARMY$_")
            elif army:
                # CIVIL=ARMY requires positional restoration from the original sprite indices.
                parts = template.split("# generic army chiefs", 1)
                assert len(parts) == 2, name
                template = parts[0] + "# generic army chiefs" + parts[1].replace("$CIVIL$", "$ARMY$")
            digest = hashlib.sha256(normalized(template).encode()).hexdigest()
            assert digest == TEMPLATE_HASHES["rt_portrait_roll_" + roll], (name, "authored payload drift")
    assert set(routings) == set(ROUTES) and calls == set(definitions)
    assert all(set(entries) == set("12345") for entries in routings.values())
    assert len(routings) == 59
    all_pics = set()
    for tag, rolls in routings.items():
        expanded = "".join(definitions[rolls[str(n)]] for n in range(1, 6))
        pics = re.findall(r"small = GFX_(\w+)", expanded)
        assert len(pics) == 20 and len(set(pics[:7])) == 7 and set(pics) <= shaders.keys(), tag
        all_pics.update(pics)
    northern = dict(direct_blocks(read("common/scripted_effects/rt_northern_staff.txt")))
    fallback = history.split("# generic army chiefs")[-1].split("# generic theorists")[0]
    fallback = fallback.rsplit("}", 1)[0]
    northern_tags = set()
    for group, tags in NORTHERN_GROUPS.items():
        name = "rt_northern_staff_" + group
        lines = [line for line in history.splitlines() if name + " = yes" in line]
        assert len(lines) == 1 and re.findall(r"original_tag = (\w+)", lines[0]) == tags.split()
        northern_tags.update(tags.split())
        body = northern[name]
        cards = re.findall(r"small = GFX_idea_rt_command_(\w+)", body)
        ids = list(range(1, 11))
        if group in ("sea", "ava", "win", "fro"):
            ids[5], ids[7] = 11, 12
        assert cards == [f"{group}_{i:02}" for i in ids], name
        def gameplay(text):
            return normalized(re.sub(r"small = GFX_idea_\w+", "small = CARD", text))
        assert gameplay(body) == gameplay(fallback), name
        all_pics.update("idea_rt_command_" + card for card in cards)
    assert northern_tags == set(re.findall(r"(?m)^([A-Z]{3})\s*=", read("common/country_tags/azir_freljord.txt")))
    assert len(northern_tags | set(routings)) == 76
    for file, stems in DIRECT_COMMAND.items():
        source = read(f"common/characters/{file}.txt")
        assert re.findall(r"small = GFX_idea_rt_command_(\w+)", source) == stems, file
        all_pics.update("idea_rt_command_" + stem for stem in stems)
    folder = "gfx/interface/ideas/rt_command"
    cards = {key.removeprefix("idea_rt_command_") for key in all_pics if key.startswith("idea_rt_command_")}
    assert cards == {p.stem for p in (ROOT / folder).glob("*.dds")}
    unique = set()
    for card in cards:
        path = f"{folder}/{card}.dds"
        assert shaders["idea_rt_command_" + card] == path, card
        data = (ROOT / path).read_bytes()
        assert data[:4] == b"DDS " and struct.unpack_from("<II", data, 12) == (67, 65), path
        assert len(data) == 128 + 65*67*4 and min(data[131::4]) == 0 and max(data[131::4]) == 255, path
        unique.add(hashlib.sha256(data).digest())
    assert len(unique) == len(cards) == 292
    hc = read("common/characters/azir_generic_high_command.txt")
    pairs = re.findall(r"large = GFX_portrait_rt_(\w+)\s+small = GFX_idea_rt_face_(\w+)", hc)
    assert len(pairs) == hc.count("small = GFX_idea_rt_face_") >= 188
    for a, b in pairs:
        assert a == b and "portrait_rt_" + a in shaders and "idea_rt_face_" + b in shaders
    ideas = []
    for path in (ROOT / "common/ideas").glob("*.txt"):
        ideas.extend(re.findall(rb"picture = (rt_face_\w+)", path.read_bytes()))
    assert all("idea_" + pic.decode() in shaders for pic in ideas)
    print(f"PASS {len(files)} DDS, {len(sets)} sets, {len(routings) + len(northern_tags)} country routes, "
          f"{len(pairs)} officer pairs, {len(extras)} additional authored icons, 181 base effects, 7 northern effects, {len(cards)} command cards, {len(ideas)} idea pictures, {len(groups)} ideology groups")


if __name__ == "__main__":
    check()
