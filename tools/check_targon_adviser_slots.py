"""Check Targon campaign appointments, recruitment and delayed commands."""
import re
from pathlib import Path
from check_champion_formation_links import direct_blocks
from validate_hoi4_mod import strip_comments

ROOT = Path(__file__).resolve().parents[1]
GAME = Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
CHARACTERS = ('TAR_leona', 'TAR_diana', 'TAR_rahvun', 'TAR_taric', 'TAR_aphelios')


def main():
    source = strip_comments((ROOT / 'common/characters/TAR_characters.txt').read_text(encoding='utf-8-sig'))
    root = dict(direct_blocks(source))['characters']
    characters = dict(direct_blocks(root))
    idea_tags = (GAME / 'common/idea_tags/00_idea.txt').read_text(encoding='utf-8-sig')
    if not re.search(r'\bcharacter_slot\s*=\s*high_command\b', idea_tags):
        raise SystemExit('Installed game no longer declares the high-command character slot')
    if not re.search(r'\bcharacter_slot\s*=\s*political_advisor\b', idea_tags):
        raise SystemExit('Installed game no longer declares the political adviser slot')
    for name in CHARACTERS:
        if name not in characters:
            raise SystemExit(f'Missing Targon character: {name}')
        matching = [body for kind, body in direct_blocks(characters[name]) if kind == 'advisor'
                    and re.search(r'\bidea_token\s*=\s*' + re.escape(name) + r'\b', body)]
        if len(matching) != 1 or not re.search(r'\bslot\s*=\s*high_command\b', matching[0]):
            raise SystemExit(f'{name}: expected one high-command adviser')
        if not re.search(r'\bcost\s*=\s*150\b', matching[0]):
            raise SystemExit(f'{name}: adviser cost changed; review intent')
    cygnus = [body for kind, body in direct_blocks(characters['TAR_cygnus']) if kind == 'advisor'
              and re.search(r'\bidea_token\s*=\s*TAR_cygnus\b', body)]
    if len(cygnus) != 1 or not all(re.search(pattern, cygnus[0]) for pattern in (
            r'\bslot\s*=\s*political_advisor\b', r'\bledger\s*=\s*civilian\b', r'\bcost\s*=\s*150\b')):
        raise SystemExit('Cygnus: expected the civilian political adviser role and cost')
    history = strip_comments((ROOT / "history/countries/TAR - Targon.txt").read_text(encoding="utf-8-sig"))
    recruited = set(re.findall(r"\brecruit_character\s*=\s*(TAR_\w+)", history))
    expected = set(CHARACTERS) | {"TAR_cygnus", "TAR_pantheon", "TAR_soraka"}
    if recruited.intersection(characters) != expected:
        raise SystemExit(f"Unexpected Targon roster: {recruited.intersection(characters) ^ expected}")
    effects = (ROOT / "common/scripted_effects/TAR_campaign_commands.txt").read_text()
    triggers = dict(direct_blocks((ROOT / "common/scripted_triggers/TAR_campaign_commands.txt").read_text()))
    for name, body in characters.items():
        roles = dict(direct_blocks(body))
        if name not in expected or name == "TAR_soraka":
            if roles.keys() & {"advisor", "corps_commander", "field_marshal", "country_leader"}:
                raise SystemExit(f"{name}: unexpected office or command")
            continue
        if "available" not in dict(direct_blocks(roles["advisor"])):
            raise SystemExit(f"{name}: missing appointment gate")
        if name in {"TAR_pantheon", "TAR_rahvun"}:
            continue
        gate = "TAR_can_appoint_" + name[4:]
        if gate not in triggers or gate not in roles["advisor"] or gate not in effects:
            raise SystemExit(f"{name}: missing shared appointment trigger")
        role = "field_marshal" if name in {"TAR_leona", "TAR_diana"} else "corps_commander"
        if (roles.keys() & {"field_marshal", "corps_commander"}
                or f"has_character = {name}" not in effects
                or len(re.findall(rf"add_{role}_role\s*=\s*{{\s*character\s*=\s*{name}\b", effects)) != 1):
            raise SystemExit(f"{name}: check delayed field command and ownership guard")
    print("Five high command, two political, one relief contact. Native availability unverified.")


if __name__ == '__main__':
    main()
