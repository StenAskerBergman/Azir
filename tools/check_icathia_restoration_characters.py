"""Check the scripted restoration transfer guard; not an engine playtest."""
import re
from pathlib import Path

from validate_hoi4_mod import matching_brace, strip_comments

ROOT = Path(__file__).resolve().parents[1]


def block_after(source, pattern):
    match = re.search(pattern, source)
    if not match:
        raise ValueError(f'Missing script block: {pattern}')
    opening = source.find('{', match.start())
    closing = matching_brace(source, opening)
    if closing is None:
        raise ValueError(f'Unclosed script block: {pattern}')
    return source[opening + 1:closing]


def main():
    text = strip_comments((ROOT / 'common/national_focus/void_focus.txt').read_text(encoding='utf-8-sig'))
    focus = block_after(text, r'focus\s*=\s*\{\s*id\s*=\s*VOI_Restoration_of_Icathia\b')
    if not re.search(r'NOT\s*=\s*\{\s*country_exists\s*=\s*ICA\s*\}', focus):
        raise SystemExit('Restoration no longer guards the non-existing ICA handover')
    transfer = block_after(focus, r'every_character\s*=\s*\{')
    limit = block_after(transfer, r'limit\s*=\s*\{')
    expected = (r'^\s*OR\s*=\s*\{\s*NOT\s*=\s*\{\s*is_character\s*=\s*VOI_Zilean\s*\}'
                r'\s*NOT\s*=\s*\{\s*has_character_flag\s*=\s*dead\s*\}\s*\}\s*$')
    if not re.fullmatch(expected, limit):
        raise SystemExit('Restoration character-transfer eligibility differs from the reviewed guard')
    if not re.search(r'\bset_nationality\s*=\s*ROOT\b', transfer):
        raise SystemExit('Restoration no longer transfers eligible characters to ROOT')
    university = block_after(text, r'focus\s*=\s*\{\s*id\s*=\s*VOI_law_university\b')
    decisions = strip_comments((ROOT / 'common/decisions/azir_voi_roster_musters.txt').read_text(encoding='utf-8-sig'))
    muster = block_after(decisions, r'VOI_muster_zilean\s*=\s*\{')
    for name, body, key in (('university', university, 'available'), ('muster', muster, 'visible')):
        gate = block_after(body, key + r'\s*=\s*\{')
        if not re.search(r'\bhas_character\s*=\s*VOI_Zilean\b', gate):
            raise SystemExit(f'{name} no longer requires Zilean to be present')
        if not re.search(r'\bVOI_Zilean\s*=\s*\{\s*NOT\s*=\s*\{\s*has_character_flag\s*=\s*dead\s*\}\s*\}', gate):
            raise SystemExit(f'{name} no longer checks that Zilean is not dead')
    print('Restoration, university and muster living-Zilean source guards checked; native behavior unverified.')


if __name__ == '__main__':
    main()
