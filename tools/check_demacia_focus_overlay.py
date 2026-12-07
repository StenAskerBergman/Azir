"""Check the Demacia focus overlay against the inspected dependency baseline.

This is a static comparison. Localization presence in installed files does not
establish effective playset order or native loading.
"""
from pathlib import Path

from validate_hoi4_mod import load_localization, parse_focuses

ROOT = Path(__file__).resolve().parents[1]
DEPENDENCY = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305')
LOCAL = ROOT / 'common/national_focus/DEM.txt'
BASE = DEPENDENCY / 'common/national_focus/DEM.txt'
CHANGED = {'DEM_call_on_the_colossus', 'DEM_demandthedragonshelp'}
TARGETED = {'DEM_a_hidden_interest': (
    'custom_effect_tooltip = DEM_dragonsHelp',
    'custom_effect_tooltip = DEM_shyvana_aid_option_tt',
), 'DEM_elevate_wisteria': (
    'custom_effect_tooltip = available_military_high_command\n\t\t\t\tcustom_effect_tooltip = "Wisteria"',
    'custom_effect_tooltip = DEM_wisteria_unavailable_tt',
), 'DEM_peace_keeper_of_western_valoran': (
    'prerequisite = { focus = DEM_establish_a_strategic_alliance  focus = DEM_establish_an_antimage_alliance  }',
    'prerequisite = { focus = DEM_establish_a_strategic_alliance focus = DEM_establish_an_antimage_alliance }',
)}


def check():
    errors = []
    current, original = parse_focuses(LOCAL), parse_focuses(BASE)
    local_by_id = {focus.focus_id: focus for focus in current}
    base_by_id = {focus.focus_id: focus for focus in original}
    if len(local_by_id) != len(current) or len(base_by_id) != len(original):
        errors.append('duplicate focus IDs in local or dependency Demacia tree')
    if set(local_by_id) != set(base_by_id):
        errors.append('local and dependency Demacia focus IDs differ')
    for focus_id in sorted(set(local_by_id) & set(base_by_id) - CHANGED):
        expected = base_by_id[focus_id].body
        if focus_id in TARGETED:
            before, after = TARGETED[focus_id]
            if expected.count(before) != 1:
                errors.append(f'expected tooltip source missing or duplicated in {focus_id}')
            expected = expected.replace(before, after, 1)
        if local_by_id[focus_id].body != expected:
            errors.append(f'unreviewed difference in inherited focus {focus_id}')
    local_keys, _ = load_localization(ROOT)
    dependency_keys, _ = load_localization(DEPENDENCY)
    if 'DEM_wisteria_unavailable_tt' not in local_keys:
        errors.append('missing local English localization: DEM_wisteria_unavailable_tt')
    for focus_id in sorted(local_by_id):
        for key in (focus_id, focus_id + '_desc'):
            if key not in local_keys and key not in dependency_keys:
                errors.append(f'missing local and dependency English localization: {key}')
    return errors, len(current)


def main():
    errors, count = check()
    for error in errors:
        print(error)
    print(f'{count} Demacia focuses compared; {len(errors)} overlay/localization failures. '
          'Inherited validator findings and effective load order require separate review.')
    if errors:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
