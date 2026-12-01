"""Check the shared Kai'Sa recruitment path; not an engine or reachability test."""
import re
import struct
from pathlib import Path
from check_champion_formation_links import direct_blocks
from validate_hoi4_mod import strip_comments

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return strip_comments((ROOT / path).read_text(encoding='utf-8-sig'))


def main():
    hiring = read('common/scripted_effects/azir_kaisa_hiring.txt')
    helper = dict(direct_blocks(hiring)).get('azir_kaisa_grant_command', '')
    ifs = [body for key, body in direct_blocks(helper) if key == 'if']
    if len(ifs) != 1:
        raise SystemExit('Kai\'Sa helper must have one guarded recruitment block')
    body = ifs[0]
    guard = re.search(r'limit\s*=\s*\{\s*NOT\s*=\s*\{\s*any_country\s*=\s*\{\s*has_character\s*=\s*VOI_Kaisa\s*\}\s*\}\s*\}', body)
    if not guard or not re.search(r'\brecruit_character\s*=\s*VOI_Kaisa\b', body[guard.end():]):
        raise SystemExit('Kai\'Sa recruitment or no-current-holder guard missing')
    if re.search(r'\bset_nationality\s*=', helper):
        raise SystemExit('Kai\'Sa helper unexpectedly transfers from an origin country')
    history = read('history/countries/VOI - Void.txt')
    if not re.search(r'recruit_character\s*=\s*VOI_Kaisa\s+retire_character\s*=\s*VOI_Kaisa', history):
        raise SystemExit('Kai\'Sa startup register/retire sequence changed')
    for path in ('common/scripted_effects/kaisa_return.txt', 'common/decisions/ZAU_kaisa_rescue.txt'):
        if not re.search(r'\bazir_kaisa_grant_command\s*=\s*yes\b', read(path)):
            raise SystemExit(f'Kai\'Sa shared helper caller missing: {path}')
    if not re.search(r'\bazir_kaisa_grant_command\s*=\s*yes\b', dict(direct_blocks(hiring)).get('azir_kaisa_accept_offer', '')):
        raise SystemExit('Kai\'Sa foreign-offer helper caller missing')
    sprites = {
        'interface/azir_kaisa_husk.gfx': {
            'GFX_portrait_ZAU_Kaisa_Husk': ('gfx/leaders/ZAU/portrait_zau_kaisa_husk_large.dds', (156, 210)),
            'GFX_portrait_ZAU_Kaisa_Husk_small': ('gfx/characters/ZAU/portrait_zau_kaisa_husk_small.dds', (65, 67)),
        },
        'interface/new_void_characters.gfx': {
            'GFX_portrait_voi_kaisa_large': ('gfx/leaders/VOI/portrait_voi_kaisa_login_anim.dds', None),
            'GFX_portrait_voi_kaisa_small': ('gfx/leaders/VOI/portrait_voi_kaisa_login_anim.dds', None),
        },
        'interface/azir_landmark_events.gfx': {
            'GFX_news_event_azir_kaisa_returns': ('gfx/event_pictures/news_event_azir_kaisa_returns.dds', None),
        },
    }
    for interface, entries in sprites.items():
        text = read(interface)
        for sprite, (texture, size) in entries.items():
            pattern = r'name\s*=\s*"?' + re.escape(sprite) + r'"?\s+texturefile\s*=\s*"?' + re.escape(texture)
            if not re.search(pattern, text):
                raise SystemExit(f"Kai'Sa sprite reference missing: {sprite}")
            data = (ROOT / texture).read_bytes()
            if data[:4] != b'DDS ' or len(data) < 128:
                raise SystemExit(f"Kai'Sa texture missing or invalid: {texture}")
            height, width = struct.unpack_from('<II', data, 12)
            if size and (width, height) != size:
                raise SystemExit(f"Kai'Sa portrait dimensions changed: {texture}")
    print("Kai'Sa portrait and event sprite source links and DDS headers checked; rendering remains unverified.")
    print('Kai\'Sa startup, guarded recipient recruitment and three caller paths checked; execution, exclusivity and role restoration require native verification.')


if __name__ == '__main__':
    main()
