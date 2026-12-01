"""Check the six existing Targon military advisers use the game high-command slot."""
import re
from pathlib import Path
from check_champion_formation_links import direct_blocks
from validate_hoi4_mod import strip_comments

ROOT = Path(__file__).resolve().parents[1]
GAME = Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
CHARACTERS = ('TAR_kayle', 'TAR_leona', 'TAR_diana', 'TAR_rahvun', 'TAR_taric', 'TAR_aphelios')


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
    print('Six Targon high-command advisers and Cygnus political adviser checked; native availability unverified.')


if __name__ == '__main__':
    main()
