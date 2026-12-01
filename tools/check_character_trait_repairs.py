"""Verify narrow existing-character trait identifier repairs against sources."""
import re
from pathlib import Path
from check_champion_formation_links import direct_blocks
from validate_hoi4_mod import strip_comments

ROOT = Path(__file__).resolve().parents[1]
BASE = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305/common/characters/MRE.txt')
MRE = ROOT / 'common/characters/MRE.txt'
EDITS = ((b'traits={ reckless }', b'traits={ trait_reckless }'),
         (b'traits={ brilliant_strategist cautious }', b'traits={ brilliant_strategist trait_cautious }'))


def main():
    expected = BASE.read_bytes()
    for old, new in EDITS:
        if expected.count(old) != 1:
            raise SystemExit('Mage Rebellion dependency trait source changed; review overlay')
        expected = expected.replace(old, new, 1)
    if MRE.read_bytes() != expected:
        raise SystemExit('Mage Rebellion character overlay differs beyond the two trait references')
    for filename, expected_traits in (
        ('NAZ_characters.txt', {'NAZ_ksante': {'pride_of_nazumah'}, 'NAZ_Tribal_Elder_Council': {'trusted'}}),
        ('XER_characters.txt', {'XER_xerath': {'hedonist', 'dictator'}}),
    ):
        text = strip_comments((ROOT / 'common/characters' / filename).read_text(encoding='utf-8-sig'))
        characters = dict(direct_blocks(dict(direct_blocks(text))['characters']))
        for name, traits in expected_traits.items():
            leaders = [body for key, body in direct_blocks(characters[name]) if key == 'country_leader']
            if not leaders or not any(traits <= set(re.findall(r'\b[A-Za-z_]\w*\b', block)) for block in leaders):
                raise SystemExit(f'{name}: expected exact leader trait references missing')
    country = strip_comments((ROOT / 'common/country_leader/Nazumah_Traits.txt').read_text(encoding='utf-8-sig'))
    generic = strip_comments((ROOT / 'common/country_leader/00_traits.txt').read_text(encoding='utf-8-sig'))
    unit = strip_comments((ROOT / 'common/unit_leader/00_traits.txt').read_text(encoding='utf-8-sig'))
    for source, names in ((country, ('pride_of_nazumah', 'trusted')),
                          (generic, ('hedonist', 'dictator')),
                          (unit, ('trait_reckless', 'trait_cautious'))):
        defined = dict(direct_blocks(dict(direct_blocks(source))['leader_traits']))
        if any(name not in defined for name in names):
            raise SystemExit(f'Expected exact trait definition missing: {names}')
    print('Nazumah, Xerath and Mage Rebellion trait references checked; native behavior unverified.')


if __name__ == '__main__':
    main()
