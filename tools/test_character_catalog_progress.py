"""Exercise detection of catalog additions, removals and status changes."""
import copy
from compare_character_catalog_progress import changes, snapshot


def main():
    country = {'tag': 'ABC', 'character roster review': 'partial',
               'recruitment routes review': 'open', '3D unit review': 'unassessed',
               'native verification': 'unassessed'}
    person = {'country_tag': 'ABC', 'character_id': 'ABC_hero', 'kind': 'person',
              'identity': 'Hero', 'defined_roles_and_gates': 'leader',
              'champion_unit_path': 'open', 'model_status': 'unbound', 'open_evidence': 'open'}
    before = snapshot([country], [person])
    changed = copy.deepcopy(person)
    changed['model_status'] = 'bound'
    new_person = dict(person, character_id='ABC_other', identity='Other')
    delta = changes(before, snapshot([dict(country, **{'native verification': 'tested'})], [changed, new_person]))
    if len(delta) != 3 or not any('native verification' in x[2] for x in delta) or not any('model_status' in x[2] for x in delta) or not any(x[2] == 'added' for x in delta):
        raise SystemExit('Catalog row changes were not detected')
    if not any(x[2] == 'removed' for x in changes(before, snapshot([country], []))):
        raise SystemExit('Catalog row removal was not detected')
    try:
        snapshot([country], [person, person])
    except ValueError:
        pass
    else:
        raise SystemExit('Duplicate character key was accepted')
    print('Catalog progress additions, changes, removals and duplicate-key fixtures passed.')


if __name__ == '__main__':
    main()
