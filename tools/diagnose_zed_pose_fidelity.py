"""Run in background Blender; compare retained bone heads, not skinned surfaces."""
import bpy
import argparse
import importlib
import json
import math
from pathlib import Path
import sys
import types

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path('E:/Downloads/League Universe/3D Models + Animations/Champions/Zed.glb')
LIVE = ROOT / 'gfx/models/units/ion_zed'
CLIPS = {'idle': 'Zed_idle1.anm', 'move': 'Zed_run.anm', 'attack': 'Zed_attack1.anm', 'death': 'Death'}


def pose(rig, frame):
    bpy.context.scene.frame_set(math.floor(frame), subframe=frame % 1)
    bpy.context.view_layer.update()
    return {bone.name: tuple(rig.matrix_world @ bone.head) for bone in rig.pose.bones}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    parser.add_argument('--linear-readback', action='store_true')
    parser.add_argument('--model-dir', type=Path, default=LIVE)
    parser.add_argument('--frame-ratio', type=float, default=1.0)
    parser.add_argument('--sample-count', type=int, default=5)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    output = args.output
    linear_readback = args.linear_readback
    if args.frame_ratio <= 0:
        parser.error('--frame-ratio must be positive')
    if args.sample_count < 2:
        parser.error('--sample-count must be at least two')
    if output.exists():
        raise SystemExit('Output exists; choose a new file')
    shim = types.ModuleType('imp')
    shim.reload = importlib.reload
    sys.modules['imp'] = shim
    sys.path.insert(0, r'E:\Downloads\Azir-HOI4-conversion')
    from io_pdx_mesh.pdx_blender import blender_import_export as pdx

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(SOURCE))
    rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    rig.scale = (1, 1, 1)  # Match the preserved Zed exporter.
    for track in rig.animation_data.nla_tracks:
        track.mute = True
    reference = {}
    for key, action_name in CLIPS.items():
        action = bpy.data.actions[action_name]
        rig.animation_data.action = action
        if action.slots:
            rig.animation_data.action_slot = action.slots[0]
        start, end = math.ceil(action.frame_range[0]), math.floor(action.frame_range[1])
        offsets = sorted(set((end-start) * n / (args.sample_count - 1)
                             for n in range(args.sample_count)))
        reference[key] = {'start': start, 'end': end,
                          'samples': {str(offset): pose(rig, start+offset) for offset in offsets}}
    result = {}
    for key in CLIPS:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        def material(data, name, texture_dir, template_only=False):
            mat = bpy.data.materials.new(name)
            mat.use_nodes = True
            return mat
        pdx.create_shader = material
        pdx.import_meshfile(str(args.model_dir / 'ION_zed.mesh'), imp_locs=False, join_materials=False)
        rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
        bpy.context.view_layer.objects.active = rig
        pdx.import_animfile(str(args.model_dir / ('ION_zed_' + key + '.anim')))
        if linear_readback:
            action = rig.animation_data.action
            bag = action.layers[0].strips[0].channelbag(rig.animation_data.action_slot)
            groups = {}
            for curve in bag.fcurves:
                if curve.data_path.endswith('.rotation_quaternion'):
                    groups.setdefault(curve.data_path, {})[curve.array_index] = curve
            for path, curves in groups.items():
                if set(curves) != {0, 1, 2, 3}:
                    raise ValueError(f'Incomplete quaternion curves: {path}')
                arrays = [curves[i].keyframe_points for i in range(4)]
                if len({len(a) for a in arrays}) != 1:
                    raise ValueError(f'Quaternion key lengths differ: {path}')
                previous = None
                for index in range(len(arrays[0])):
                    if len({round(a[index].co.x, 6) for a in arrays}) != 1:
                        raise ValueError(f'Quaternion key times differ: {path}')
                    current = [a[index].co.y for a in arrays]
                    if previous is not None and sum(a*b for a, b in zip(previous, current)) < 0:
                        for array in arrays:
                            point = array[index]
                            point.co.y *= -1
                            point.handle_left.y *= -1
                            point.handle_right.y *= -1
                        current = [-v for v in current]
                    previous = current
            for curve in bag.fcurves:
                for point in curve.keyframe_points:
                    point.interpolation = 'LINEAR'
                curve.update()
        samples = []
        for offset, src in reference[key]['samples'].items():
            dst = pose(rig, 1 + float(offset) * args.frame_ratio)
            names = sorted(set(src) & set(dst))
            if not names:
                raise SystemExit(f'{key}: no matching source bones')
            errors = {name: math.dist(src[name], dst[name]) for name in names}
            samples.append({'offset': float(offset), 'matched_bones': len(names),
                            'rms': math.sqrt(sum(v*v for v in errors.values()) / len(errors)),
                            'maximum': max(errors.values()),
                            'worst': sorted(errors.items(), key=lambda x: x[1], reverse=True)[:5]})
        result[key] = {'source_start': reference[key]['start'], 'source_end': reference[key]['end'], 'samples': samples}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    for key, data in result.items():
        worst = max(data['samples'], key=lambda x: x['maximum'])
        print('POSE_CHECK', key, 'samples', len(data['samples']), 'max', worst['maximum'], 'bone', worst['worst'][0][0])
    print('Readback interpolation:', 'linear plus quaternion sign continuity' if linear_readback else 'importer default')
    print('Bone heads only; coordinate conventions and engine interpolation remain unverified.')


if __name__ == '__main__':
    main()
