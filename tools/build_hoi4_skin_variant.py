"""Convert one animated Champion GLB into a selectable HOI4 entity variant.

Run inside Blender with --background --python-exit-code 1 --python this-file --
SOURCE.glb OUTPUT_DIR ENTITY_NAME BASE_ENTITY_ASSET BASE_MESH_FILE

Pass `- -` for the base-asset and base-mesh arguments to derive the reduced
skeleton and four state clips from the source GLB. Later variants of that
champion can reuse this first package.

The base package supplies the reduced skeleton and animation IDs. This script
keeps that skeleton, remaps any extra skin weights to the nearest retained
ancestor, exports a PDX mesh, and writes the entity/pdxmesh registrations.
Texture conversion to DDS is a separate texconv step.
"""
import json
import logging
import math
import re
import sys
import types
from pathlib import Path
import bpy

args = sys.argv[sys.argv.index("--") + 1:]
if len(args) != 5:
    raise SystemExit("Expected SOURCE.glb OUTPUT_DIR ENTITY_NAME BASE_ENTITY_ASSET BASE_MESH_FILE")
source = Path(args[0])
out = Path(args[1]).resolve()
entity_name = args[2]
base_asset = Path(args[3]) if args[3] != "-" else None
base_mesh = Path(args[4]) if args[4] != "-" else None
use_existing_base = base_asset is not None and base_mesh is not None
entity_out = Path(__file__).resolve().parents[1] / "gfx" / "entities"
if not source.is_file() or (use_existing_base and (not base_asset.is_file() or not base_mesh.is_file())):
    raise SystemExit("Source GLB or base entity package file does not exist")
out.mkdir(parents=True, exist_ok=True)
entity_out.mkdir(parents=True, exist_ok=True)

addon_root = Path(r"E:\Downloads\Azir-HOI4-conversion")
addon_path = addon_root / "io_pdx_mesh"
package = types.ModuleType("io_pdx_mesh")
package.__path__ = [str(addon_path)]
sys.modules[package.__name__] = package
import io_pdx_mesh.pdx_data as pdx_data
package.pdx_data = pdx_data
package.IO_PDX_LOG = logging.getLogger("io_pdx")
blender_package = types.ModuleType("io_pdx_mesh.pdx_blender")
blender_package.__path__ = [str(addon_path / "pdx_blender")]
sys.modules[blender_package.__name__] = blender_package
from io_pdx_mesh.pdx_blender import blender_import_export as pdx

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(source))
rig = next((obj for obj in bpy.context.scene.objects if obj.type == "ARMATURE"), None)
if rig is None:
    raise SystemExit(f"No armature in {source.name}")
meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH" and obj.find_armature() == rig]
if not meshes:
    raise SystemExit(f"No armature-bound meshes in {source.name}")
root_bones = [bone.name for bone in rig.data.bones if bone.parent is None]
if not root_bones:
    raise SystemExit(f"{source.name}: rig has no root bone")
root_name = root_bones[0]

# Use the established country package's skeleton when available. Otherwise
# derive a compact skeleton from weighted bones and their ancestors.
if use_existing_base:
    base_pdx = pdx.pdx_data.read_meshfile(str(base_mesh))
    base_skeleton = base_pdx.find(".//skeleton")
    if base_skeleton is None:
        raise SystemExit(f"Base mesh has no skeleton: {base_mesh}")
    keep = {bone.tag for bone in base_skeleton}
    missing = keep - {bone.name for bone in rig.data.bones}
    if missing:
        # League skins sometimes export a different armature despite sharing
        # the same champion. Give that skin its own compact skeleton/actions.
        use_existing_base = False
        keep = set()
    else:
        for name in list(keep):
            bone = rig.data.bones[name]
            while bone.parent:
                bone = bone.parent
                keep.add(bone.name)
        if len(keep) > 50 or (len(keep) >= 50 and root_name not in keep):
            # A skin can add another parent above a bone in the source base.
            # If that makes the reused skeleton too large, derive a compact
            # skeleton and export this skin's own animation set instead.
            use_existing_base = False
            keep = set()
if not use_existing_base:
    weights_by_bone = {}
    for obj in meshes:
        for vertex in obj.data.vertices:
            for assignment in vertex.groups:
                name = obj.vertex_groups[assignment.group].name
                weights_by_bone[name] = weights_by_bone.get(name, 0.0) + assignment.weight
    weighted = set(weights_by_bone) & {bone.name for bone in rig.data.bones}
    keep = set(weighted)
    for name in list(keep):
        bone = rig.data.bones.get(name)
        while bone and bone.parent:
            bone = bone.parent
            keep.add(bone.name)
    # A model needs the armature root even when it carries no vertex weight.
    keep.add(root_name)
    if len(keep) > 50:
        # Rank core joints ahead of fingers, props and secondary deformers,
        # while always adding the ancestor chain required by the exporter.
        def rank_joint(name):
            compact = re.sub(r"[^a-z]", "", name.casefold())
            score = 0
            for terms, points in (
                (("root", "pelvis", "hip", "hips"), 10000),
                (("spine", "chest", "torso"), 9000),
                (("neck", "head"), 8000),
                (("shoulder", "clavicle", "upperarm", "uparm", "arm"), 7000),
                (("forearm", "lowerarm", "elbow"), 6500),
                (("thigh", "upleg", "upperleg", "leg"), 6500),
                (("knee", "calf", "shin", "lowerleg"), 6000),
                (("foot", "ankle", "toe"), 5500),
                (("hand", "wrist"), 4000),
            ):
                if any(term in compact for term in terms):
                    score = max(score, points)
            if any(term in compact for term in ("finger", "thumb", "weapon", "prop", "hair", "cloth")):
                score = min(score, 1000)
            return score

        # Reserve one of the export slots for the armature root so the final
        # safety check cannot turn a valid 50-bone set into 51.
        chosen = {root_name}
        ranked = sorted(weighted,
                        key=lambda name: (-rank_joint(name), -weights_by_bone[name], name.casefold()))
        for name in ranked:
            candidate = {name}
            bone = rig.data.bones.get(name)
            while bone and bone.parent:
                bone = bone.parent
                candidate.add(bone.name)
            if len(chosen | candidate) <= 50:
                chosen |= candidate
        if not chosen:
            raise SystemExit(f"{source.name}: could not reduce skeleton to 50 joints")
        keep = chosen
keep.add(root_name)
if len(keep) > 50:
    raise SystemExit(f"{source.name}: base skeleton needs {len(keep)} bones")

for obj in meshes:
    name_to_group = {group.name: group for group in obj.vertex_groups}
    remap = {}
    for group_name in name_to_group:
        if group_name in keep:
            remap[group_name] = group_name
            continue
        bone = rig.data.bones.get(group_name)
        while bone and bone.name not in keep:
            bone = bone.parent
        remap[group_name] = bone.name if bone else root_name
    # Merge dropped influences into the retained parent; normalize each vertex.
    merged = {}
    for vertex in obj.data.vertices:
        weights = {}
        for assignment in vertex.groups:
            old_name = obj.vertex_groups[assignment.group].name
            new_name = remap[old_name]
            weights[new_name] = weights.get(new_name, 0.0) + assignment.weight
        total = sum(weights.values())
        if total:
            merged[vertex.index] = {name: weight / total for name, weight in weights.items()}
    for group in list(obj.vertex_groups):
        obj.vertex_groups.remove(group)
    groups = {name: obj.vertex_groups.new(name=name) for name in sorted(keep)}
    for vertex_id, weights in merged.items():
        for name, weight in weights.items():
            groups[name].add([vertex_id], weight, "REPLACE")

# Bake KHR_texture_transform into the UV coordinates because PDX materials do
# not store that glTF extension. The importer's material slot order follows the
# source material order.
with source.open("rb") as handle:
    header = handle.read(20)
    json_length = int.from_bytes(header[12:16], "little")
    gltf = json.loads(handle.read(json_length))
materials_json = gltf.get("materials", [])
for obj in meshes:
    uv = obj.data.uv_layers.active
    if not uv:
        raise SystemExit(f"{source.name}: mesh {obj.name} has no UV map")
    for poly in obj.data.polygons:
        slot = poly.material_index
        if slot >= len(materials_json):
            continue
        pbr = materials_json[slot].get("pbrMetallicRoughness", {})
        tex = pbr.get("baseColorTexture", {})
        transform = tex.get("extensions", {}).get("KHR_texture_transform", {})
        sx, sy = transform.get("scale", [1.0, 1.0])
        ox, oy = transform.get("offset", [0.0, 0.0])
        if (sx, sy, ox, oy) == (1.0, 1.0, 0.0, 0.0):
            continue
        for loop_index in poly.loop_indices:
            x, y = uv.data[loop_index].uv
            uv.data[loop_index].uv = (x * sx + ox, 1.0 - ((1.0 - y) * sy + oy))

# Export embedded base-color maps to PNG and point the PDX exporter at the DDS
# files which texconv will create next.
texture_paths = {}
for obj in meshes:
    for slot, material in enumerate(obj.data.materials):
        if material is None or id(material) in texture_paths:
            continue
        if not material.use_nodes:
            raise SystemExit(f"{source.name}: material has no node graph: {material.name}")
        image_node = next((node for node in material.node_tree.nodes
                           if node.type == "TEX_IMAGE" and node.image is not None), None)
        if image_node is None:
            # Some League GLBs use a constant-color or transparent material
            # for small trim and effects. Bake its imported material color so
            # the PDX exporter still gets a conventional texture input.
            image = bpy.data.images.new(f"{material.name}_base_color", width=1, height=1, alpha=True)
            color = tuple(max(0.0, min(1.0, float(c))) for c in material.diffuse_color)
            image.pixels = color
            image_node = material.node_tree.nodes.new("ShaderNodeTexImage")
            image_node.image = image
        else:
            image = image_node.image
        filename = f"texture_{len(texture_paths):02d}.png"
        png = out / filename
        image.filepath_raw = str(png)
        image.file_format = "PNG"
        image.save()
        dds = png.with_suffix(".dds")
        image.filepath = str(dds)
        texture_paths[id(material)] = dds
        nodes = material.node_tree.nodes
        nodes.clear()
        image_node = nodes.new("ShaderNodeTexImage")
        image_node.image = image
        principled = nodes.new("ShaderNodeBsdfPrincipled")
        output = nodes.new("ShaderNodeOutputMaterial")
        material.node_tree.links.new(image_node.outputs["Color"], principled.inputs["Base Color"])
        if "Alpha" in image_node.outputs and "Alpha" in principled.inputs:
            material.node_tree.links.new(image_node.outputs["Alpha"], principled.inputs["Alpha"])
        material.node_tree.links.new(principled.outputs["BSDF"], output.inputs["Surface"])
        material["shader"] = "PdxMeshStandard"

# Remove unretained skeleton nodes after remapping weights, then export mesh.
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="EDIT")
root_edit = rig.data.edit_bones.get(root_name)
for bone in list(rig.data.edit_bones):
    if bone.name in keep and bone.parent is None and bone.name != root_name:
        world_matrix = bone.matrix.copy()
        bone.parent = root_edit
        bone.use_connect = False
        bone.matrix = world_matrix
for bone in list(rig.data.edit_bones):
    if bone.name not in keep:
        rig.data.edit_bones.remove(bone)
bpy.ops.object.mode_set(mode="OBJECT")
for bone in rig.data.bones:
    if bone.name in keep and bone.get("pdxIgnoreJoint"):
        del bone["pdxIgnoreJoint"]
if len(rig.data.bones) > 50:
    raise SystemExit(f"{source.name}: exported rig exceeds 50 bones")
export_bone_names = {bone.name for bone in pdx.get_skeleton_hierarchy(rig)}
weighted_group_names = {
    obj.vertex_groups[assignment.group].name
    for obj in meshes for vertex in obj.data.vertices for assignment in vertex.groups
    if assignment.weight > 0.0001
}
unresolved_groups = weighted_group_names - export_bone_names
if unresolved_groups:
    raise SystemExit(f"{source.name}: weights reference non-exported bones: {sorted(unresolved_groups)}")

mesh_stem = entity_name.removesuffix("_entity")
mesh_name = mesh_stem + "_mesh"
mesh_path = out / f"{mesh_stem}.mesh"
pdx.export_meshfile(str(mesh_path), exp_locs=False, plain_txt=False)

# Reuse the base entity's animations and size, or export the source's best
# matching idle, movement, attack and death actions for a new champion.
scale = "0.025"
animation_types = {}
if use_existing_base:
    base_text = base_asset.read_text(encoding="utf-8-sig")
    for line in base_text.splitlines():
        if line.strip().startswith("scale ="):
            scale = line.split("=", 1)[1].strip()
            break
    base_gfx_path = base_asset.with_suffix(".gfx")
    if not base_gfx_path.is_file():
        raise SystemExit(f"Missing base graphics registration: {base_gfx_path}")
    base_gfx = base_gfx_path.read_text(encoding="utf-8-sig")
    for anim_id, anim_type in re.findall(r'animation\s*=\s*\{\s*id\s*=\s*"([^"]+)"\s*type\s*=\s*"([^"]+)"\s*\}', base_gfx):
        animation_types[anim_id] = anim_type
else:
    rig.animation_data_create()
    action_list = list(bpy.data.actions)
    specs = {
        "idle": ("idle", "stand"), "move": ("run", "walk", "move"),
        "attack": ("attack", "basic", "strike", "slash", "crit"),
        "death": ("death", "die"),
    }
    selected_actions = {}
    for state, terms in specs.items():
        candidates = [a for a in action_list
                      if any(term in a.name.casefold() for term in terms)]
        if not candidates:
            if state == "idle" and action_list:
                candidates = action_list[:]
            elif state in selected_actions:
                candidates = [selected_actions["idle"]]
            else:
                candidates = [selected_actions["idle"]]
        candidates.sort(key=lambda action: (
            0 if state == "idle" and "idle1" in action.name.casefold() else
            0 if state == "move" and "run" in action.name.casefold() else
            0 if state == "attack" and "attack1" in action.name.casefold() else
            0 if state == "death" and "death" in action.name.casefold() else 1,
            len(action.name), action.name.casefold()))
        selected_actions[state] = candidates[0]
    animations_asset = []
    for state, action in selected_actions.items():
        animation_type = f"{mesh_stem}_{state}_animation"
        animation_file = f"{mesh_stem}_{state}.anim"
        rig.animation_data.action = action
        if hasattr(action, "slots") and len(action.slots):
            rig.animation_data.action_slot = action.slots[0]
        first = math.ceil(action.frame_range[0])
        last = math.floor(action.frame_range[1])
        pdx.export_animfile(str(out / animation_file), frame_start=first, frame_end=last, plain_txt=False)
        animations_asset.append(f'animation = {{ name = "{animation_type}" file = "{animation_file}" }}')
        animation_types[state] = animation_type
    (out / f"{out.name}_animations.asset").write_text("\n".join(animations_asset) + "\n", encoding="utf-8", newline="\n")
states = [
    ("idle", "idle", ""), ("training", "idle", ""),
    ("move", "move", ""), ("retreat", "move", ""),
    ("attack", "attack", ""), ("support_attack", "attack", ""),
    ("defend", "attack", ""), ("death", "death", " looping = no"),
]
asset = [f'entity = {{\n    name = "{entity_name}"\n    pdxmesh = "{mesh_name}"\n    default_state = "idle"\n    scale = {scale}']
for state, animation, extra in states:
    asset.append(f'    state = {{ name = "{state}" animation = "{animation}" animation_blend_time = 0.3{extra} }}')
asset.append("}\n")
(entity_out / f"{mesh_stem}.asset").write_text("\n".join(asset), encoding="utf-8", newline="\n")

required = ("idle", "move", "attack", "death")
if any(anim not in animation_types for anim in required):
    raise SystemExit(f"Base graphics file lacks required animation mapping: {base_gfx_path}")
gfx = ["objectTypes = {", "    pdxmesh = {", f'        name = "{mesh_name}"',
       f'        file = "gfx/models/units/{out.name}/{mesh_path.name}"']
for anim in required:
    gfx.append(f'        animation = {{ id = "{anim}" type = "{animation_types[anim]}" }}')
gfx.extend(["    }", "}", ""])
(entity_out / f"{mesh_stem}.gfx").write_text("\n".join(gfx), encoding="utf-8", newline="\n")
print(f"SKIN_VARIANT_EXPORTED {source.name} {entity_name} {len(rig.data.bones)} bones {len(texture_paths)} material textures")
