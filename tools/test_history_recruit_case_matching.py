"""Keep exact IDs distinct from case-only identity leads in the report."""
import csv
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory

import report_unmatched_character_recruits as report
import report_scripted_recruit_matches as scripted
import join_character_catalog as join
from report_local_recruit_definitions import classify
from join_character_catalog import definition_matches, norm


def main():
    sample = {'TAR_Alune': [{'character_id': 'TAR_Alune'}]}
    if classify('TAR_Alune', sample, {'tar_alune': sample['TAR_Alune']})[0] != 'exact-case definition lead':
        raise SystemExit('Local recruit exact-definition fixture failed')
    if classify('TAR_alune', sample, {'tar_alune': sample['TAR_Alune']})[0] != 'case-only definition lead':
        raise SystemExit('Local recruit case-only-definition fixture failed')
    if classify('missing', sample, {})[0] != 'no modeled definition lead':
        raise SystemExit('Local recruit missing-definition fixture failed')
    exact, variant = definition_matches('TAR_alune', {'tar_alune': [
        {'character_id': 'TAR_Alune'}, {'character_id': 'TAR_alune'}]})
    if [r['character_id'] for r in exact] != ['TAR_alune'] or [r['character_id'] for r in variant] != ['TAR_Alune']:
        raise SystemExit('Definition-join case classification fixture failed')
    if norm("K'Sante") != norm('Ksante'):
        raise SystemExit('Model-name normalization fixture failed')
    with TemporaryDirectory(prefix='recruit-join-fixture-') as directory:
        root = Path(directory)
        (root/'Alune.glb').touch()
        values = {
            'Runeterra Character Catalog - history entry leads.csv': [
                {'operation': 'recruit_character', 'target': 'TAR_alune', 'tag': 'TAR',
                 'layer': 'fixture', 'path': 'history.txt', 'line': '1'}],
            'Runeterra Character Catalog - all definition leads.csv': [
                {'character_id': 'TAR_Alune', 'name_or_key': 'Alune', 'layer': 'fixture',
                 'path': 'characters.txt', 'line': '1', 'roles': 'advisor'}],
        }
        with patch.object(join, 'DOC', root), patch.object(join, 'ARCHIVE', root), \
                patch.object(join, 'read', side_effect=lambda name: values[name]):
            join.generate()
            join.generate(check=True)
            output = root/'Runeterra Character Catalog - recruited character joins.csv'
            with output.open(encoding='utf-8-sig', newline='') as source:
                row = next(csv.DictReader(source))
            if (row['matching_definition_count'] != '0' or row['case_only_definition_count'] != '1'
                    or not row['normalized_model_name_leads'].endswith('Alune.glb')):
                raise SystemExit('Recruit-definition join fixture classified its inputs incorrectly')
            output.write_text('stale', encoding='utf-8')
            try:
                join.generate(check=True)
            except SystemExit:
                pass
            else:
                raise SystemExit('Stale recruit-definition join was accepted')
    values = {
        report.REVIEWS: [],
        report.REVIEWED: [{'country_tag': 'TAR', 'character_id': 'TAR_Alune'}],
        report.HISTORY: [
            {'tag': 'TAR', 'target': 'TAR_Alune', 'operation': 'recruit_character',
             'layer': 'local', 'path': 'local.txt', 'line': '1', 'review': 'unreviewed'},
            {'tag': 'TAR', 'target': 'TAR_alune', 'operation': 'recruit_character',
             'layer': 'upstream', 'path': 'upstream.txt', 'line': '2', 'review': 'unreviewed'},
        ],
    }
    with patch.object(report, 'rows', side_effect=lambda path: values[path]):
        result = report.render()
    if '`TAR_Alune`' in result or '`TAR_alune`' not in result or 'Case-only country-ledger ID match: TAR_Alune' not in result:
        raise SystemExit('Case-sensitive recruit reconciliation fixture failed')
    values = {
        'reviewed character paths.csv': [{'country_tag': 'TAR', 'character_id': 'TAR_Alune',
                                          'identity': 'Alune', 'kind': 'person'}],
        'scripted character call leads.csv': [{'character_id': 'TAR_alune', 'operation': 'recruit_character',
                                               'layer': 'local', 'path': 'test.txt', 'line': '1'}],
    }
    with patch.object(scripted, 'rows', side_effect=lambda name: values[name]):
        result = scripted.render()
    if '**No exact ID match — review**; case-only leads: TAR_Alune' not in result:
        raise SystemExit('Scripted recruit case-only fixture failed')
    print('Exact history and scripted recruit IDs are distinguished from case-only variants.')


if __name__ == '__main__':
    main()
