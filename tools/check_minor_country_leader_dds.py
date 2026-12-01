"""Verify three lossless portrait format repairs and their recovery archive."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
ARCHIVE = ROOT / 'output/minor-country-leader-dds-repair-2026-11-29.zip'
PATHS = ('gfx/leaders/Holdrum/holdrumleader.dds',
         'gfx/leaders/Kalstead/kalstedleader.dds',
         'gfx/leaders/Nockmirch/nockmirchleader.dds')
ADDITIONAL_PATHS = tuple('gfx/leaders/' + name for name in (
    'Arbormark/arborleader.dds', 'Boleham/bolehamleader.dds',
    'Conquerer Isles/explorerCI.dds', 'The Delverhold/delverholdleader.dds',
    'Kumangra/kumangraleader.dds', 'Piltover/thecouncil.dds',
    'Palclyff/palclyffleader.dds', 'Rijenland/rijenleader.dds',
    'Skaggorn/skaggornleader.dds', 'Stonewall/stonewallleader.dds',
    'The Gray Claw/grayclawleader.dds', 'Tokogol/tokogolleader.dds',
    'Ursine/volibear.dds', 'Varju/varjuleader.dds',
    'Warmasons/warmasonsleader.dds', "Winter's Claw/sejuani.dds",
    'Zaun/vander.dds', 'Aurma/aurmaleader.dds'))
ADDITIONAL_ARCHIVE = ROOT / 'output/additional-leader-dds-repair-2026-11-29.zip'
ASHE_PATHS = ('gfx/leaders/Avarosa/ashe.dds',)
ASHE_ARCHIVE = ROOT / 'output/ashe-leader-dds-repair-2026-11-29.zip'


def check_archive(archive_path, paths):
    with ZipFile(archive_path) as archive:
        if archive.testzip():
            raise SystemExit('Portrait repair archive CRC failure')
        receipt = json.loads(archive.read('receipt.json'))
        for name in paths:
            source = (SOURCE / name).read_bytes()
            installed = (ROOT / name).read_bytes()
            if archive.read('original/' + name) != source or archive.read('converted/' + name) != installed:
                raise SystemExit(f'Portrait source or installed archive mismatch: {name}')
            if (sha256(source).hexdigest() != receipt[name]['source_sha256'] or
                    sha256(installed).hexdigest() != receipt[name]['converted_sha256']):
                raise SystemExit(f'Portrait receipt hash mismatch: {name}')
            with Image.open(BytesIO(source)) as old, Image.open(BytesIO(installed)) as new:
                if (old.format != 'JPEG' or new.format != 'DDS' or old.size != new.size or
                        ImageChops.difference(old.convert('RGB'), new.convert('RGB')).getbbox() is not None):
                    raise SystemExit(f'Portrait format or decoded RGB mismatch: {name}')

def main():
    check_archive(ARCHIVE, PATHS)
    check_archive(ADDITIONAL_ARCHIVE, ADDITIONAL_PATHS)
    check_archive(ASHE_ARCHIVE, ASHE_PATHS)
    print('22 DDS portraits match decoded source pixels and recovery archives; native rendering unverified.')


if __name__ == '__main__':
    main()
