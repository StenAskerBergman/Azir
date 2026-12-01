"""Regression checks for character-transfer attribution in catalog reports."""
from pathlib import Path
from tempfile import TemporaryDirectory

from report_scoped_character_transfers import index_identifiers, scopes


def main():
    index = index_identifiers([{'character_id': 'TAR_Alune'}, {'character_id': 'TAR_alune'},
                               {'character_id': 'TAR_diana'}, {'character_id': 'TAR_diana'}])
    if 'tar_alune' in index or index.get('tar_diana') != 'TAR_diana':
        raise AssertionError('Case-colliding definitions must stay unresolved')
    fixture = '''TAR_diana = { set_nationality = TAR }
set_nationality = { character = TAR_rahvun target_country = PREV }
every_character = { set_nationality = ROOT }
set_nationality = { character = unknown target_country = TAR }
TAR_diana = { every_character = { set_nationality = ROOT } }
TAR_Diana = { set_nationality = TAR }
set_nationality = { character = TAR_Rahvun target_country = PREV }
'''
    expected = {
        1: [('TAR_diana', 'TAR', 'enclosing scope')],
        2: [('TAR_rahvun', 'PREV', 'explicit argument')],
        3: [('', 'ROOT', 'unresolved')],
        4: [('', 'TAR', 'unresolved explicit argument')],
        5: [('', 'ROOT', 'unresolved')],
        6: [('TAR_diana', 'TAR', 'case-only enclosing scope')],
        7: [('TAR_rahvun', 'PREV', 'case-only explicit argument')],
    }
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'transfers.txt'
        path.write_text(fixture, encoding='utf-8')
        actual = dict(scopes(path, {'tar_diana': 'TAR_diana', 'tar_rahvun': 'TAR_rahvun'}))
    if actual != expected:
        raise AssertionError(f'Character-transfer attribution changed: {actual!r}')
    print('Character-transfer parser regression cases passed.')


if __name__ == '__main__':
    main()
