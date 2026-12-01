"""Check derived small portraits against the inspected Freljord registrations.

Presence and source matching do not establish effective playset loading, visual
acceptance, character recruitment or native rendering.
"""
import csv
import hashlib
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'documentation/Runeterra Character Catalog - Freljord small portrait candidates.csv'
INTERFACE = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3475789614/interface/runeterra-freljord-characters.gfx')
OTHER_LAYERS = (
    Path('E:/SteamLibrary/steamapps/workshop/content/394360/3475789614'),
    Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305'),
    Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701'),
)


def check():
    with MANIFEST.open(encoding='utf-8-sig', newline='') as source:
        rows = list(csv.DictReader(source))
    interface = INTERFACE.read_text(encoding='utf-8-sig', errors='replace')
    registrations = set(re.findall(r'\btexturefile\s*=\s*"([^"\r\n]+)"', interface, re.I))
    errors, seen = [], set()
    for row in rows:
        dest = row['destination']
        if dest in seen:
            errors.append(f'duplicate candidate: {dest}')
        seen.add(dest)
        path = (ROOT / dest).resolve()
        if not path.is_relative_to(ROOT.resolve()):
            errors.append(f'destination escapes checkout: {dest}')
            continue
        if dest not in registrations:
            errors.append(f'add-on does not register destination: {dest}')
        for layer in OTHER_LAYERS:
            if (layer / dest).is_file():
                errors.append(f'previously missing portrait now exists in {layer}: {dest}; review override')
        source = Path(row['source'])
        if not source.is_file() or hashlib.sha256(source.read_bytes()).hexdigest() != row['source_sha256']:
            errors.append(f'source missing or changed: {source}')
        if not path.is_file():
            errors.append(f'candidate missing: {dest}')
            continue
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != row['sha256']:
            errors.append(f'candidate changed: {dest}')
        if len(data) < 128 or data[:4] != b'DDS ' or struct.unpack_from('<II', data, 12) != (67, 65):
            errors.append(f'candidate is not a 65x67 DDS: {dest}')
    return errors, len(rows)


def main():
    errors, count = check()
    for error in errors:
        print(error)
    print(f'{count} Freljord portrait candidates checked; {len(errors)} source or file failures. '
          'Add-on loading and native rendering remain unverified.')
    if errors:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
