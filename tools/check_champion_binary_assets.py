"""Read the converted PDX binary files and check textures and clip skeletons.

Requires the locally installed io_pdx_mesh parser. This is a structural check,
not evidence that HOI4 loads or renders the model or plays a whole animation.
"""
import argparse
import math
import re
import sys
import types
from pathlib import Path

from check_champion_asset_packages import PACKAGES, CLIPS, ROOT, STATE_CLIPS
from catalog_existing_unit_graphics import STEMS

# HOI4's gfx/FX/pdxmesh.shader declares matBones[50] for these mesh effects.
PDXMESH_MAX_BONES = 50
PDXMESH_INFLUENCES = 4


def skeleton_order_errors(skeleton):
    """Check the parent-first convention used by this conversion pipeline.

    This convention prevents a demonstrated Blender readback failure; it is
    not a claim that every HOI4 mesh must use this particular ordering.
    """
    errors = []
    for position, bone in enumerate(skeleton):
        index = bone.attrib.get('ix', [])
        parent = bone.attrib.get('pa', [])
        bind = bone.attrib.get('tx', [])
        if len(index) != 1 or not isinstance(index[0], int) or index[0] != position:
            errors.append(f'{bone.tag}: skeleton index does not match its position')
        if parent and (len(parent) != 1 or not isinstance(parent[0], int) or not 0 <= parent[0] < position):
            errors.append(f'{bone.tag}: parent is invalid or appears after child')
        if len(bind) != 12 or not all(isinstance(v, (int, float)) and math.isfinite(v) for v in bind):
            errors.append(f'{bone.tag}: inverse bind matrix must have 12 finite values')
    return errors


def geometry_errors(root):
    """Check each exported material mesh, including otherwise silent empty meshes."""
    errors = []
    meshes = list(root.iter('mesh'))
    skeletons = list(root.iter('skeleton'))
    bone_count = len(skeletons[0]) if len(skeletons) == 1 else 0
    if not meshes:
        return ['no material meshes']
    for index, mesh in enumerate(meshes, 1):
        positions = mesh.attrib.get('p', [])
        triangles = mesh.attrib.get('tri', [])
        label = f'material mesh {index}'
        if not positions or len(positions) % 3 or not all(math.isfinite(x) for x in positions):
            errors.append(f'{label}: missing, malformed or non-finite positions')
            continue
        vertices = len(positions) // 3
        normals = mesh.attrib.get('n', [])
        if len(normals) != vertices * 3 or not all(math.isfinite(x) for x in normals):
            errors.append(f'{label}: missing, malformed or non-finite normals')
        elif any(sum(normals[n + k] ** 2 for k in range(3)) < 1e-12
                 for n in range(0, len(normals), 3)):
            errors.append(f'{label}: zero-length normal')
        uv = mesh.attrib.get('u0', [])
        # Coordinates outside 0ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Å“1 can intentionally tile a texture.
        if len(uv) != vertices * 2 or not all(math.isfinite(x) for x in uv):
            errors.append(f'{label}: missing, malformed or non-finite texture coordinates')
        if not triangles or len(triangles) % 3 or any(i < 0 or i >= vertices for i in triangles):
            errors.append(f'{label}: missing, malformed or out-of-range triangles')
        skin = mesh.find('skin')
        if skin is None or not skin.attrib.get('ix') or not skin.attrib.get('w'):
            errors.append(f'{label}: missing skin weights or indices')
        elif len(skin.attrib['ix']) != len(skin.attrib['w']):
            errors.append(f'{label}: skin weight/index counts differ')
        else:
            indices, weights = skin.attrib['ix'], skin.attrib['w']
            counts = skin.attrib.get('bones', [])
            slots = counts[0] if len(counts) == 1 else 0
            if not isinstance(slots, int) or slots <= 0 or len(weights) != vertices * slots:
                errors.append(f'{label}: skin influence count does not match vertices')
                continue
            if slots != PDXMESH_INFLUENCES:
                errors.append(f'{label}: shader expects four skin influences per vertex')
                continue
            if any(not math.isfinite(w) or w < 0 or w > 1.0001 for w in weights):
                errors.append(f'{label}: invalid skin weights')
            if bone_count and any(w > 1e-7 and (i < 0 or i >= bone_count)
                                  for i, w in zip(indices, weights)):
                errors.append(f'{label}: weighted bone index out of range')
            if any(abs(sum(weights[n:n + slots]) - 1) > 0.01
                   for n in range(0, len(weights), slots)):
                errors.append(f'{label}: skin weights do not sum to one')
            # The game shader reconstructs the fourth weight from the first three.
            if any(abs((1 - sum(weights[n:n + 3])) - weights[n + 3]) > 1e-5
                   or 1 - sum(weights[n:n + 3]) < -1e-5
                   for n in range(0, len(weights), slots)):
                errors.append(f'{label}: reconstructed fourth skin weight is inconsistent')
    return errors


def tangent_errors(root):
    """Check tangent fields, including individual zero-length vertices."""
    errors = []
    for index, part in enumerate(root.iter('mesh'), 1):
        vertices = len(part.attrib.get('p', [])) // 3
        tangents = part.attrib.get('ta', [])
        if len(tangents) != vertices * 4 or not all(math.isfinite(value) for value in tangents):
            errors.append(f'material mesh {index}: missing, malformed or non-finite tangent')
            continue
        for i in range(0, len(tangents), 4):
            if sum(tangents[i+k] ** 2 for k in range(3)) < 1e-12:
                errors.append(f'material mesh {index}: zero tangent at vertex {i // 4}')
    return errors


def reviewed_frame_errors(root, vertices, handedness=None):
    """Check reviewed fallback vertices cannot regress to parallel frames."""
    part = next(root.iter('mesh'))
    normals, tangents = part.attrib.get('n', []), part.attrib.get('ta', [])
    errors = []
    for index in vertices:
        normal = normals[3*index:3*index+3]
        tangent = tangents[4*index:4*index+3]
        if len(normal) != 3 or len(tangent) != 3:
            errors.append(f'vertex {index}: missing normal or tangent')
            continue
        nlen = math.sqrt(sum(value*value for value in normal))
        tlen = math.sqrt(sum(value*value for value in tangent))
        if nlen < 1e-6 or tlen < 1e-6 or abs(sum(a*b for a, b in zip(normal, tangent)) / (nlen*tlen)) > 0.01:
            errors.append(f'vertex {index}: repaired tangent frame is not perpendicular')
        if handedness is not None and (len(tangents) <= 4*index+3 or tangents[4*index+3] != handedness):
            errors.append(f'vertex {index}: repaired tangent handedness changed')
    return errors


def near_parallel_frame_warnings(root, threshold=0.015):
    """Report poorly conditioned nonzero frames; this is not a rendering test."""
    warnings = []
    for part_index, part in enumerate(root.iter('mesh'), 1):
        normals, tangents = part.attrib.get('n', []), part.attrib.get('ta', [])
        if len(normals) % 3 or len(tangents) != len(normals)//3*4:
            continue  # Structural validators report malformed arrays separately.
        for vertex in range(len(normals)//3):
            n = normals[3*vertex:3*vertex+3]
            t = tangents[4*vertex:4*vertex+3]
            if not all(math.isfinite(value) for value in n+t):
                continue
            nlen = math.sqrt(sum(value*value for value in n))
            tlen = math.sqrt(sum(value*value for value in t))
            if nlen < 1e-6 or tlen < 1e-6:
                continue  # Zero vectors are structural failures, not warnings.
            cross = (n[1]*t[2]-n[2]*t[1], n[2]*t[0]-n[0]*t[2], n[0]*t[1]-n[1]*t[0])
            sine = math.sqrt(sum(value*value for value in cross))/(nlen*tlen)
            if sine < threshold:
                warnings.append(f'material mesh {part_index}: vertex {vertex}, normalized cross {sine:.8g}')
    return warnings


def animation_errors(root):
    """Check PDX clip headers and channel lengths, not motion fidelity."""
    info, samples = root.find('info'), root.find('samples')
    if info is None or samples is None:
        return ['missing info or samples block']
    count, joints, fps = (info.attrib.get(k, []) for k in ('sa', 'j', 'fps'))
    if (len(count) != 1 or not isinstance(count[0], int) or count[0] <= 0 or
            len(joints) != 1 or joints[0] != len(info) or len(fps) != 1 or
            not math.isfinite(fps[0]) or fps[0] <= 0):
        return ['invalid frame count, joint count or frame rate']
    errors = []
    names = [bone.tag for bone in info]
    if len(set(names)) != len(names):
        errors.append('duplicate animation bone names')
    flags = []
    for bone in info:
        raw_flags = bone.attrib.get('sa', [])
        if len(raw_flags) != 1 or not isinstance(raw_flags[0], str):
            errors.append(f'{bone.tag}: missing or malformed sample flags')
            flags.append('')
        else:
            flag = raw_flags[0]
            if any(c not in 'tqs' for c in flag) or len(set(flag)) != len(flag):
                errors.append(f'{bone.tag}: unsupported or duplicate sample flags')
            flags.append(flag)
        for key, expected in (('t', 3), ('q', 4), ('s', 1)):
            values = bone.attrib.get(key, [])
            if len(values) != expected or not all(isinstance(v, (float, int)) and math.isfinite(v) for v in values):
                errors.append(f'{bone.tag}: expected {expected} finite initial {key} value(s)')
            elif key == 'q' and abs(math.sqrt(sum(v * v for v in values)) - 1) > 0.01:
                errors.append(f'{bone.tag}: initial quaternion is not normalized')
    for channel, width in (('t', 3), ('q', 4), ('s', 1)):
        values = samples.attrib.get(channel, [])
        expected = sum(channel in f for f in flags) * count[0] * width
        if len(values) != expected:
            errors.append(f'{channel} sample count {len(values)} does not match {expected}')
        if any(not math.isfinite(v) for v in values):
            errors.append(f'{channel} samples contain non-finite values')
        elif channel == 'q' and len(values) % 4 == 0 and any(
                abs(math.sqrt(sum(v * v for v in values[i:i + 4])) - 1) > 0.01
                for i in range(0, len(values), 4)):
            errors.append('quaternion samples are not normalized')
    # Samples are frame-major, with animated bones ordered as in info. Compare
    # like components across frames; quaternion q and -q represent one pose.
    # A valid but frozen clip is not evidence of actual animation.
    if not errors:
        frames = count[0]
        changing = False
        for channel, width in (('t', 3), ('q', 4), ('s', 1)):
            values = samples.attrib.get(channel, [])
            stride = sum(channel in f for f in flags) * width
            if not stride:
                continue
            first = values[:stride]
            for frame in range(1, frames):
                current = values[frame * stride:(frame + 1) * stride]
                if channel == 'q':
                    changing = any(
                        min(sum((first[k+i] - current[k+i]) ** 2 for i in range(4)),
                            sum((first[k+i] + current[k+i]) ** 2 for i in range(4))) > 1e-10
                        for k in range(0, stride, 4))
                else:
                    changing = any(abs(a - b) > 1e-5 for a, b in zip(first, current))
                if changing:
                    break
            if changing:
                break
        if not changing:
            errors.append('clip has no changing sampled transforms')
    return errors


def xayah_anchor_errors(mesh, animation):
    """Guard the split-cape origin contract; this does not verify engine transforms."""
    errors = []
    skeleton = mesh.find('.//skeleton')
    anchor = skeleton.find('cape_anchor') if skeleton is not None else None
    identity = (1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)
    matrix = anchor.attrib.get('tx', []) if anchor is not None else []
    if (anchor is None or anchor.attrib.get('pa') or len(matrix) != len(identity) or
            any(not math.isfinite(a) or abs(a-b) > 1e-6 for a, b in zip(matrix, identity))):
        errors.append('cape anchor is not an identity root in the mesh')
    info = animation.find('info')
    track = info.find('cape_anchor') if info is not None else None
    if track is None:
        errors.append('cape anchor animation track missing')
    else:
        values = track.attrib
        expected = {'t': (0, 0, 0), 'q': (0, 0, 0, 1), 's': (1,)}
        if values.get('sa') != [''] or any(
            len(values.get(key, [])) != len(target) or
            any(not math.isfinite(a) or abs(a-b) > 1e-6 for a, b in zip(values.get(key, []), target))
            for key, target in expected.items()
        ):
            errors.append('cape anchor is not fixed at identity in the clip')
    return errors


def existing_package_errors(read_meshfile):
    """Validate the older registered Azir/Void meshes and their local clips."""
    errors = []
    clip_count = 0
    for stem in STEMS:
        try:
            registration = (ROOT / 'gfx/entities' / (stem + '.gfx')).read_text(encoding='utf-8-sig')
            match = re.search(r'file\s*=\s*"(gfx/models/units/[^"\r\n]+\.mesh)"', registration)
            if not match:
                errors.append(f'{stem}: mesh registration missing')
                continue
            path = ROOT / match.group(1)
            entity_text = (ROOT / 'gfx/entities' / (stem + '.asset')).read_text(encoding='utf-8-sig')
            mesh_name = re.search(r'\bpdxmesh\s*=\s*"([^"]+)"', entity_text)
            registered_name = re.search(r'\bpdxmesh\s*=\s*\{\s*name\s*=\s*"([^"]+)"', registration)
            if not mesh_name or not registered_name or mesh_name.group(1) != registered_name.group(1):
                errors.append(f'{stem}: entity does not select registered mesh')
            states = re.findall(r'state\s*=\s*\{\s*name\s*=\s*"([^"]+)"\s+animation\s*=\s*"([^"]+)"', entity_text)
            ids = dict(re.findall(r'animation\s*=\s*\{\s*id\s*=\s*"([^"]+)"\s+type\s*=\s*"([^"]+)"', registration))
            animation_text = '\n'.join(p.read_text(encoding='utf-8-sig') for p in path.parent.glob('*.asset'))
            files = dict(re.findall(r'animation\s*=\s*\{\s*name\s*=\s*"([^"]+)"\s+file\s*=\s*"([^"]+)"', animation_text))
            if not set(STATE_CLIPS).issubset({state for state, _ in states}):
                errors.append(f'{stem}: standard unit animation state missing')
            for state, animation_id in states:
                animation_name = ids.get(animation_id)
                clip_name = files.get(animation_name)
                if not clip_name or not (path.parent / clip_name).is_file():
                    errors.append(f'{stem}: state {state} has no complete animation registration')
            mesh = read_meshfile(str(path))
            errors.extend(f'{stem}: {error}' for error in geometry_errors(mesh))
            skeletons = list(mesh.iter('skeleton'))
            if len(skeletons) != 1:
                errors.append(f'{stem}: expected one skeleton, found {len(skeletons)}')
                continue
            errors.extend(f'{stem}: {error}' for error in skeleton_order_errors(skeletons[0]))
            bones = [node.tag for node in skeletons[0]]
            if not bones or len(bones) != len(set(bones)) or len(bones) > PDXMESH_MAX_BONES:
                errors.append(f'{stem}: invalid or oversized skeleton')
            textures = [name for material in mesh.iter('material') for key in ('diff', 'n', 'spec')
                        for name in material.attrib.get(key, [])]
            if not textures or any(not (path.parent / name).is_file() for name in textures):
                errors.append(f'{stem}: missing material textures')
            clips = sorted(path.parent.glob('*.anim'))
            if not clips:
                errors.append(f'{stem}: no animation files')
            for clip in clips:
                clip_count += 1
                animation = read_meshfile(str(clip))
                errors.extend(f'{stem}: {clip.name}: {error}' for error in animation_errors(animation))
                info = animation.find('info')
                if info is None or [node.tag for node in info] != bones:
                    errors.append(f'{stem}: {clip.name}: animation skeleton differs from mesh')
        except (OSError, ValueError, NotImplementedError, IndexError, KeyError) as exc:
            errors.append(f'{stem}: unable to read existing package: {exc}')
    return errors, clip_count


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--parser-dir', type=Path, default=Path(r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh'))
    args = parser.parse_args(argv)
    if not (args.parser_dir / 'pdx_data.py').is_file():
        parser.error('io_pdx_mesh parser not found; pass --parser-dir')
    package = types.ModuleType('io_pdx_mesh')
    package.__path__ = [str(args.parser_dir)]
    sys.modules['io_pdx_mesh'] = package
    from io_pdx_mesh.pdx_data import read_meshfile

    errors = []
    xayah_clips = {}
    # No zero-length tangents are currently accepted in converted packages.
    known_tangents = {}
    tangent_warnings = []
    frame_warnings = []
    for prefix in PACKAGES:
        folder = ROOT / 'gfx/models/units' / prefix.lower()
        try:
            mesh = read_meshfile(str(folder / (prefix + '.mesh')))
            errors.extend(f'{prefix}: {problem}' for problem in geometry_errors(mesh))
            frame_warnings.extend(f'{prefix}: {problem}' for problem in near_parallel_frame_warnings(mesh))
            for problem in tangent_errors(mesh):
                if problem in known_tangents.get(prefix, set()):
                    tangent_warnings.append(f'{prefix}: {problem}')
                else:
                    errors.append(f'{prefix}: {problem}')
            if prefix == 'ION_xayah':
                part = next(mesh.iter('mesh'))
                tangents = part.attrib.get('ta', [])
                if len(tangents) <= 4*3286+3 or tangents[4*3286+3] != -1.0:
                    errors.append('ION_xayah: repaired vertex 3286 handedness changed')
            if prefix == 'IXT_nidalee_cougar':
                errors.extend(f'{prefix}: {problem}' for problem in reviewed_frame_errors(mesh, (3, 4, 5, 290), -1.0))
            if prefix == 'FRT_braum':
                errors.extend(f'{prefix}: {problem}' for problem in reviewed_frame_errors(mesh, (4441,), 1.0))
                errors.extend(f'{prefix}: {problem}' for problem in reviewed_frame_errors(mesh, (4515, 4523), -1.0))
            if prefix == 'FRT_olaf':
                errors.extend(f'{prefix}: {problem}' for problem in reviewed_frame_errors(mesh, (1270,), -1.0))
            skeletons = list(mesh.iter('skeleton'))
            if len(skeletons) != 1:
                errors.append(f'{prefix}: expected one skeleton, found {len(skeletons)}')
                continue
            errors.extend(f'{prefix}: {problem}' for problem in skeleton_order_errors(skeletons[0]))
            bones = [node.tag for node in skeletons[0]]
            if not bones or len(bones) != len(set(bones)):
                errors.append(f'{prefix}: empty or duplicate skeleton names')
            if len(bones) > PDXMESH_MAX_BONES:
                errors.append(f'{prefix}: {len(bones)} bones exceed the PDX mesh shader limit of {PDXMESH_MAX_BONES}')
            if prefix == 'ION_xayah' and 'cape_anchor' not in bones:
                errors.append('ION_xayah: cape attachment bone missing')
            textures = []
            for material in mesh.iter('material'):
                if material.attrib.get('shader') == ['PdxMeshStandard']:
                    for key in ('diff', 'n', 'spec'):
                        if not material.attrib.get(key):
                            errors.append(f'{prefix}: PdxMeshStandard material missing {key} texture')
                for key in ('diff', 'n', 'spec'):
                    textures.extend(material.attrib.get(key, []))
            if not textures:
                errors.append(f'{prefix}: mesh has no texture references')
            for name in textures:
                if not (folder / name).is_file():
                    errors.append(f'{prefix}: referenced texture missing: {name}')
            for clip in CLIPS:
                anim = read_meshfile(str(folder / (prefix + '_' + clip + '.anim')))
                errors.extend(f'{prefix}: {clip}: {problem}' for problem in animation_errors(anim))
                if prefix == 'ION_xayah':
                    errors.extend(f'{prefix}: {clip}: {problem}' for problem in xayah_anchor_errors(mesh, anim))
                info = anim.find('info')
                if info is None:
                    errors.append(f'{prefix}: {clip} has no animation info')
                    continue
                tracks = [node.tag for node in info]
                if prefix in ('ION_xayah', 'ION_xayah_wing'):
                    xayah_clips[(prefix, clip)] = (info.attrib.get('fps'), info.attrib.get('sa'))
                if tracks != bones:
                    errors.append(f'{prefix}: {clip} skeleton differs from mesh ({len(tracks)} tracks, {len(bones)} bones)')
        except (OSError, ValueError, NotImplementedError, IndexError, KeyError) as exc:
            errors.append(f'{prefix}: unable to read binary: {exc}')
    if 'ION_xayah' in PACKAGES and 'ION_xayah_wing' in PACKAGES:
        for clip in CLIPS:
            body = xayah_clips.get(('ION_xayah', clip))
            wing = xayah_clips.get(('ION_xayah_wing', clip))
            if body is None or wing is None or body != wing or not all(body):
                errors.append(f'ION_xayah: body and wing {clip} frame count or rate differs or is missing')
    legacy_errors, legacy_clips = existing_package_errors(read_meshfile)
    errors.extend(legacy_errors)
    for error in errors:
        print('FAIL:', error)
    for warning in tangent_warnings:
        print('WARN: unresolved', warning)
    for warning in frame_warnings:
        print('WARN: near-parallel shading frame:', warning)
    print(f'{len(PACKAGES)} converted and {len(STEMS)} existing packages checked; {legacy_clips} existing clips; {len(errors)} binary-structure failures')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
