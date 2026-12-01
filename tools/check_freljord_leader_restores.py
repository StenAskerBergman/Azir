"""Check the source-backed Freljord leader restores; no engine verification."""
import hashlib
from pathlib import Path
from check_champion_formation_links import ROOT

ADDON = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3475789614')
QUARIOR = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305')
CASES = (('FRT', 'trundle', 'FRT - Frost Troll.txt'),
         ('NBC', 'tryndamere', 'NBC - Northern Barbarian Clan.txt'))


def main():
    for tag, name, history in CASES:
        source = (ADDON / 'common/characters' / f'{tag}.txt').read_text(encoding='utf-8-sig')
        expected = source.replace(f'name= {tag}_{name}', f'name= "{name.title()}"')
        for size in ('large', 'small'):
            expected = expected.replace(f'GFX_portrait_{tag}_{name}_{size}',
                                        f'"gfx/characters/{tag}/portrait_{tag}_{name}_{size}.dds"')
            local = ROOT / 'gfx/characters' / tag / f'portrait_{tag}_{name}_{size}.dds'
            if not local.is_file() or local.read_bytes()[:4] != b'DDS ':
                raise SystemExit(f'{tag}: missing or invalid {size} portrait')
        actual = (ROOT / 'common/characters' / f'{tag}.txt').read_text(encoding='utf-8-sig')
        if actual != expected:
            raise SystemExit(f'{tag}: restored definition differs from source except name and portrait bindings')
        large = f'gfx/characters/{tag}/portrait_{tag}_{name}_large.dds'
        if hashlib.sha256((ROOT / large).read_bytes()).digest() != hashlib.sha256((ADDON / large).read_bytes()).digest():
            raise SystemExit(f'{tag}: large portrait differs from source')
        if f'recruit_character = {tag}_{name}' not in (QUARIOR / 'history/countries' / history).read_text(encoding='utf-8-sig'):
            raise SystemExit(f'{tag}: modeled starting history no longer recruits identity')
    print('Trundle and Tryndamere definitions match source roles; histories and portrait files checked. Runtime and load order unverified.')


if __name__ == '__main__':
    main()
