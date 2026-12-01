"""Verify that an older, parseable cougar probe cannot masquerade as current."""
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
import zipfile

from check_champion_binary_assets import geometry_errors
from check_ixt_reflection_overlay import ROOT, check, read_meshfile


def main():
    current = ROOT / 'output/ixt-combined-comparison-after-cougar-tangent-2026-11-29.zip'
    old = ROOT / 'output/nidalee-cougar-pdx-reflection-probe-2026-11-29.zip'
    with TemporaryDirectory(prefix='ixt-stale-fixture-') as directory, \
            zipfile.ZipFile(current) as combined, zipfile.ZipFile(old) as historical:
        root = Path(directory)
        for name in combined.namelist():
            path = PurePosixPath(name)
            if not path.parts or path.parts[0] != 'overlay':
                continue
            if path.is_absolute() or '..' in path.parts:
                raise ValueError('Unsafe comparison archive path')
            target = root.joinpath(*path.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(combined.read(name))
        overlay = root / 'overlay'
        if check(overlay) != 6:
            raise ValueError('Current reflection comparison failed before the fixture')
        graph = overlay / 'gfx/models/units/ixt_reflect_probe_neeko/ixt_reflect_probe_neeko_animations.asset'
        original_graph = graph.read_text(encoding='utf-8-sig')
        swapped = original_graph.replace('IXT_neeko_idle.anim', 'temporary.anim', 1).replace(
            'IXT_neeko_attack.anim', 'IXT_neeko_idle.anim', 1).replace('temporary.anim', 'IXT_neeko_attack.anim', 1)
        graph.write_text(swapped, encoding='utf-8')
        try:
            check(overlay)
        except ValueError as error:
            if 'animation graph mismatch' not in str(error):
                raise
        else:
            raise ValueError('Swapped Ixtal animation references were accepted')
        graph.write_text(original_graph, encoding='utf-8')
        candidate = overlay / 'gfx/models/units/ixt_reflect_probe_nidalee_cougar/IXT_nidalee_cougar.mesh'
        candidate.write_bytes(historical.read('candidate/IXT_nidalee_cougar.mesh'))
        if geometry_errors(read_meshfile(str(candidate))):
            raise ValueError('Historical fixture no longer passes basic geometry checks')
        try:
            check(overlay)
        except ValueError as error:
            if 'candidate file differs from verified archive' not in str(error):
                raise
        else:
            raise ValueError('Stale historical cougar candidate was accepted')
    print('Current Ixtal comparison passes; swapped clips and stale cougar candidate rejected.')


if __name__ == '__main__':
    main()
