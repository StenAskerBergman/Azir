"""Stage a reversible PDX reflection probe; never writes to the source directory.

Run structural, pose, surface and native checks before considering any use.
"""
from pathlib import Path
import argparse,sys,types,json,hashlib,re
m=types.ModuleType('io_pdx_mesh');m.__path__=[r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh'];sys.modules['io_pdx_mesh']=m
from io_pdx_mesh.pdx_data import read_meshfile,write_meshfile,write_animfile
parser=argparse.ArgumentParser(description='Stage an X-reflected PDX mesh and clips; not runtime-verified.')
parser.add_argument('--source-dir',type=Path,required=True);parser.add_argument('--stem',required=True);parser.add_argument('--output-dir',type=Path,required=True)
args=parser.parse_args();src=args.source_dir;out=args.output_dir;stem=args.stem
if not re.fullmatch(r'[A-Za-z0-9_]+',stem):raise SystemExit('Stem must contain only letters, digits and underscores')
if not src.is_dir():raise SystemExit('Source directory does not exist')
if out.resolve().is_relative_to(src.resolve()):raise SystemExit('Output must be outside the source directory')
for name in [stem+'.mesh']+[f'{stem}_{state}.anim' for state in ('idle','move','attack','death')]:
 if not (src/name).is_file():raise SystemExit(f'Missing source file: {name}')
if out.exists():raise SystemExit('probe already exists')
out.mkdir()
def vec3(values):
 assert len(values)%3==0
 for i in range(0,len(values),3):values[i]*=-1
def quat(values):
 assert len(values)%4==0
 for i in range(0,len(values),4):values[i+1]*=-1;values[i+2]*=-1
mesh=read_meshfile(str(src/(stem+'.mesh')))
for locators in mesh.iter('locator'):
 if len(locators) or locators.attrib:raise SystemExit('Nonempty locators require a separately reviewed reflection')
for part in mesh.iter('mesh'):
 for key in ('p','n'):
  if key in part.attrib:vec3(part.attrib[key])
 if 'ta' in part.attrib:
  v=part.attrib['ta'];assert len(v)%4==0
  for i in range(0,len(v),4):v[i]*=-1;v[i+3]*=-1
 if 'tri' in part.attrib:
  v=part.attrib['tri'];assert len(v)%3==0
  for i in range(0,len(v),3):v[i+1],v[i+2]=v[i+2],v[i+1]
 if 'boundingsphere' in part.attrib:part.attrib['boundingsphere'][0]*=-1
for box in mesh.iter('aabb'):
 lo=box.attrib['min'];hi=box.attrib['max'];lo[0],hi[0]=-hi[0],-lo[0]
for sk in mesh.iter('skeleton'):
 for bone in sk:
  x=bone.attrib['tx'];assert len(x)==12
  for col in range(3):
   for row in range(3):x[col*3+row]*=(-1 if (col==0) != (row==0) else 1)
  x[9]*=-1
write_meshfile(str(out/(stem+'.mesh')),mesh)
for state in ('idle','move','attack','death'):
 a=read_meshfile(str(src/f'{stem}_{state}.anim'))
 for bone in a.find('info'):
  vec3(bone.attrib['t']);quat(bone.attrib['q'])
 samples=a.find('samples')
 if 't' in samples.attrib:vec3(samples.attrib['t'])
 if 'q' in samples.attrib:quat(samples.attrib['q'])
 write_animfile(str(out/f'{stem}_{state}.anim'),a)
files=[src/(stem+'.mesh')]+[src/f'{stem}_{x}.anim' for x in ('idle','move','attack','death')]
(out/'receipt.json').write_text(json.dumps({'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files},'scope':'diagnostic reflection only; not game verified or installed'},indent=2))
print('Staged reflected PDX mesh and four clips; native behavior unverified')
