import sys,types,pathlib,json,struct
from pathlib import Path
pkg=types.ModuleType('io_pdx_mesh');pkg.__path__=['E:/Downloads/Azir-HOI4-conversion/io_pdx_mesh'];sys.modules['io_pdx_mesh']=pkg
from io_pdx_mesh import pdx_data as pdx
d=Path('E:/Downloads/League Universe/3D Models + Animations/Champions')
files=[*[(d/'Blitzcrank'/f'{x}_blitzcrank.glb') for x in ('rustiest','rustier','rusty')],d/'Blitzcrank.glb',d/'Zac.glb']
if __name__=='__main__':
 for f in files:
  b=f.read_bytes(); j=json.loads(b[20:20+struct.unpack_from('<I',b,12)[0]])
  print(f.name,[(p['material'],j['accessors'][p['indices']]['count']) for m in j['meshes'] for p in m['primitives']],[(i,n.get('name'),n.get('scale')) for i,n in enumerate(j['nodes']) if 'mesh' in n or i==0],j['accessors'][j['meshes'][0]['primitives'][0]['attributes']['POSITION']]['max'])
  if f.stem=='Zac':print([a['name'] for a in j['animations'] if 'run' in a['name'].lower()],[m.get('pbrMetallicRoughness',{}).get('baseColorTexture') for m in j['materials']])
 for ext in ['mesh','anim']:
  x=pdx.read_meshfile(str(next(Path('gfx/models/owbentity/assaultron').glob('*.'+ext))))
  for node in list(x.iter())[:10]:print(node.tag, {k:v[:12] for k,v in node.attrib.items()})
