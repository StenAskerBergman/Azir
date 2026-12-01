"""Inventory selected pre-existing model packages used by champion units.

This is a file/reference inventory, not a full asset dependency resolver or
engine test. Run again after changing the listed registrations or folders.
"""
import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'documentation/Runeterra Character Catalog - existing unit graphics.csv'
STEMS = ('shurima_azir_champion', 'shurima_sand_soldier', 'voi_voidling',
         'voi_reksai', 'voi_rift_herald', 'voi_roster_belveth', 'voi_roster_remora',
         'voi_roster_kogmaw', 'voi_roster_chogath', 'voi_roster_kaisa',
         'voi_roster_jax', 'voi_roster_zilean')


def main():
    rows, errors = [], []
    for stem in STEMS:
        gfx = ROOT / 'gfx/entities' / (stem + '.gfx')
        asset = ROOT / 'gfx/entities' / (stem + '.asset')
        if not gfx.is_file() or not asset.is_file():
            errors.append(f'{stem}: missing entity registration')
            continue
        text = gfx.read_text(encoding='utf-8-sig')
        found = re.search(r'file\s*=\s*"(gfx/models/units/[^"\r\n]+\.mesh)"', text)
        if not found:
            errors.append(f'{stem}: mesh reference not found')
            continue
        mesh = ROOT / found.group(1)
        if not mesh.is_file():
            errors.append(f'{stem}: mesh missing: {mesh}')
            continue
        folder = mesh.parent
        files = [gfx, asset] + sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in {'.mesh', '.dds', '.anim', '.asset'})
        if not any(p.suffix.lower() == '.dds' for p in files):
            errors.append(f'{stem}: no DDS textures found')
        animation_text = '\n'.join(p.read_text(encoding='utf-8-sig') for p in files if p.suffix.lower() == '.asset' and p.parent == folder)
        for animation in re.findall(r'file\s*=\s*"([^"]+\.anim)"', animation_text):
            if not (folder / animation).is_file():
                errors.append(f'{stem}: registered animation missing: {animation}')
        for path in files:
            data = path.read_bytes()
            rows.append({'package': stem, 'path': path.relative_to(ROOT).as_posix(),
                         'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data),
                         'verification': 'selected local file and registration inventory; dependencies and native behavior unverified'})
    if errors:
        for error in errors:
            print('FAIL:', error)
        raise SystemExit(1)
    with OUT.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=('package', 'path', 'sha256', 'bytes', 'verification'))
        writer.writeheader()
        writer.writerows(rows)
    print(f'{len(STEMS)} selected existing registrations; {len(rows)} files inventoried; full dependency closure and game loading unverified')


if __name__ == '__main__':
    main()
