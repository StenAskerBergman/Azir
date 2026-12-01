"""Check exact owner, aliases and multiple companion files in the source report."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import struct

import report_unassigned_source_models as report


def main():
    previous = report.ARCHIVE
    previous_rows = report.rows
    try:
        with TemporaryDirectory() as directory:
            report.ARCHIVE = Path(directory)
            folder = report.ARCHIVE / 'Base Forms and Companions'
            folder.mkdir()
            for name in ('Nidalee - Cougar.glb', 'Nunu & Willump - Snowball.glb',
                         'Zyra - Seed.glb', 'Zyra - Vine Lasher.glb', 'Zyran - Other.glb'):
                (folder / name).touch()
            assert [p.name for p in report.companion_sources('Nidalee')] == ['Nidalee - Cougar.glb']
            assert [p.name for p in report.companion_sources('Nunu')] == ['Nunu & Willump - Snowball.glb']
            assert [p.name for p in report.companion_sources('Zyra')] == ['Zyra - Seed.glb', 'Zyra - Vine Lasher.glb']
            assert not report.companion_sources('Nida')
            missing = {'identity': 'Alune', 'source_glb': ''}
            assert report.regional_source(missing) == (None, False)
            (report.ARCHIVE / 'Alune.glb').touch()
            assert report.regional_source(missing) == (report.ARCHIVE / 'Alune.glb', True)
            # Exercise the rendered report, not only the path helper.
            (report.ARCHIVE / 'Alune.glb').unlink()
            lead = {'region': 'Targon', 'identity': 'Alune', 'country_records': '',
                    'source_glb': '', 'source_animation_entries': ''}
            report.rows = lambda name: [lead] if name == 'regional champion leads.csv' else []
            assert 'No exact top-level champion GLB in snapshot' in report.render()
            content = json.dumps({'meshes': [{}], 'skins': [{}], 'animations': [{}]}).encode('utf8')
            header = struct.pack('<4sIII4s', b'glTF', 2, 20 + len(content), len(content), b'JSON')
            (report.ARCHIVE / 'Alune.glb').write_bytes(header + content)
            assert 'new exact-name source; reconcile regional ledger' in report.render()
            no_consumer = {'qiyana': {}, 'milio': {}}
            assert report.needs_review({'identity': 'Qiyana', 'country_records': 'IXT:IXT_qiyana'}, no_consumer)
            assert report.needs_review({'identity': 'Milio', 'country_records': 'IXT:candidate:Milio | VOI:VOI_Milio'}, no_consumer)
            assert report.needs_review({'identity': 'Milio', 'country_records': 'IXT:candidate:Milio | VOI:VOI_Milio'},
                                       {'milio': {'other_local_script_references': 'example'}})
            assert report.needs_review({'identity': 'Neeko', 'country_records': 'HAR:lore:HAR:Neeko'},
                                       {'neeko': {'other_local_script_references': 'example'}})
            assert report.needs_review({'identity': "Kai'Sa", 'country_records': 'VOI:VOI_Kaisa | NAZ:VOI_Kaisa'},
                                       {"kai'sa": {'non_debug_decision_references': 'VOI_muster_kaisa'}})
            assert not report.needs_review({'identity': 'Qiyana', 'country_records': 'IXT:IXT_qiyana'},
                                           {'qiyana': {'non_debug_decision_references': 'example'}})
    finally:
        report.ARCHIVE = previous
        report.rows = previous_rows
    print('Companion source matching regression cases passed.')


if __name__ == '__main__':
    main()
