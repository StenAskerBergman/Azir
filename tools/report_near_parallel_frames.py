"""Inventory exceptionally near-parallel converted shading frames.

The threshold is a diagnostic heuristic, not a rendering or defect verdict.
Meshes, consumers, source layers and native appearance need separate review.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys
import types

from check_champion_asset_packages import PACKAGES, ROOT
from check_champion_binary_assets import near_parallel_frame_warnings

OUTPUT = ROOT / 'documentation/Runeterra Character Catalog - near-parallel shading frames.json'
MANIFEST = ROOT / 'documentation/Runeterra Character Catalog - converted asset manifest.csv'


def render():
    package = types.ModuleType('io_pdx_mesh')
    package.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
    sys.modules['io_pdx_mesh'] = package
    from io_pdx_mesh.pdx_data import read_meshfile

    consumers = {}
    with MANIFEST.open(encoding='utf-8-sig', newline='') as source:
        for row in csv.DictReader(source, strict=True):
            consumers.setdefault(row['package'], (row['consumers'], row['debug_consumers']))
    results = []
    for prefix in PACKAGES:
        path = ROOT / 'gfx/models/units' / prefix.lower() / (prefix+'.mesh')
        frames = near_parallel_frame_warnings(read_meshfile(str(path)))
        if frames:
            normal, debug = consumers[prefix]
            results.append({'package': prefix, 'mesh': path.relative_to(ROOT).as_posix(),
                            'mesh_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                            'normal_consumer_leads': normal, 'debug_consumer_leads': debug,
                            'frames': frames})
    return json.dumps({'threshold': 'normalized |normal cross tangent| < 0.015; nonzero inputs only',
                       'limits': 'Diagnostic lead only. Shader appearance, active consumer and source fidelity require review.',
                       'packages': results}, indent=2) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args(argv)
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            raise SystemExit('Near-parallel shading-frame report is missing or stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8', newline='')
    print('Near-parallel shading-frame report checked; native appearance remains unverified.')


if __name__ == '__main__':
    main()
