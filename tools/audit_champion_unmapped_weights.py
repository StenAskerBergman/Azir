"""Run with Blender --background --python-exit-code 1 --python SCRIPT -- SOURCE.glb RECEIPT.json.

Report source weight assigned to bones absent from a conversion receipt. This
detects dropped weights, not incorrect remapping or animation quality. Optional
third argument includes only faces with material index below that number; use
only when the exporter demonstrably discarded all other materials.
"""
import bpy,sys,json
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:]
source,receipt=args[:2]
material_limit=int(args[2]) if len(args)>2 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=source)
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE')
meshes=[o for o in bpy.data.objects if o.type=='MESH' and o.find_armature()==rig]
r=json.loads(Path(receipt).read_text()); keep=set(r['retained']); remap=r['remap']; missing={};total=0
for mesh in meshes:
 included = {i for face in mesh.data.polygons if material_limit is None or face.material_index < material_limit for i in face.vertices}
 for v in mesh.data.vertices:
  if v.index not in included: continue
  for g in v.groups:
   name=mesh.vertex_groups[g.group].name;total+=g.weight
   if name not in keep and name not in remap:missing[name]=missing.get(name,0)+g.weight
print('WEIGHT_AUDIT',Path(source).name,'TOTAL',round(total,2),'UNMAPPED',round(sum(missing.values()),2),'BONES',sorted((k,round(v,2)) for k,v in missing.items() if v>.001))

if sum(missing.values()) > 0.001:
 raise SystemExit(1)
