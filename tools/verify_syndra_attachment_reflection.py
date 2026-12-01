"""Verify staged Syndra attachment reflection against its source archive.

This checks binary reflection and structure only. It does not establish
source-effect fidelity, gameplay availability, or native rendering.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import zipfile

from check_champion_binary_assets import animation_errors, geometry_errors, skeleton_order_errors
from verify_ixt_reflection_probes import read_meshfile, same_tree, unreflect_animation, unreflect_mesh

ROOT = Path(__file__).resolve().parents[1]
CASES = (
    ('syndra-orb-attachment-probe-2026-11-29.zip', 'syndra_orb_attachment_probe_v2_2026_11_29'),
    ('syndra-orb-attachment-reflected-2026-11-29.zip', 'syndra_orb_attachment_reflected_2026_11_29'),
)


def main():
    names = ['ION_syndra.mesh'] + [f'ION_syndra_{x}.anim' for x in ('idle', 'move', 'attack', 'death')]
    with TemporaryDirectory(prefix='azir_syndra_reflection_') as tmp:
        root = Path(tmp)
        for index, (archive, prefix) in enumerate(CASES):
            with zipfile.ZipFile(ROOT / 'output' / archive) as z:
                if z.testzip() is not None:
                    raise ValueError(f'CRC failure: {archive}')
                for name in names:
                    (root / f'{index}_{name}').write_bytes(z.read(f'{prefix}/{name}'))
        original = read_meshfile(str(root / '0_ION_syndra.mesh'))
        reflected = read_meshfile(str(root / '1_ION_syndra.mesh'))
        if not same_tree(original, unreflect_mesh(reflected)):
            raise ValueError('Reflected mesh does not invert to original')
        skeletons = list(reflected.iter('skeleton'))
        if len(skeletons) != 1:
            raise ValueError('Expected one skeleton')
        errors = geometry_errors(reflected) + skeleton_order_errors(skeletons[0])
        for name in names[1:]:
            original = read_meshfile(str(root / f'0_{name}'))
            reflected = read_meshfile(str(root / f'1_{name}'))
            if not same_tree(original, unreflect_animation(reflected)):
                raise ValueError(f'Reflected clip does not invert to original: {name}')
            errors.extend(f'{name}: {e}' for e in animation_errors(reflected))
        if errors:
            raise ValueError('; '.join(errors))
    print('Syndra attachment mesh and four clips invert exactly and pass structural checks; native behavior unverified.')


if __name__ == '__main__':
    main()
