from pathlib import Path
import csv,hashlib,collections,json,re,sys,types
ROOT=Path(__file__).resolve().parent.parent
WORK=Path(r'C:/Users/stena/.codex/visualizations/2026/11/28/01a21f83-df4a-7953-b271-6b80be1e4968')
PLUGIN=Path(r'E:/Downloads/Azir-HOI4-conversion/io_pdx_mesh');mod=types.ModuleType('io_pdx_mesh');mod.__path__=[str(PLUGIN)];sys.modules['io_pdx_mesh']=mod
from io_pdx_mesh.pdx_data import read_meshfile
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source={}
for p in WORK.glob('export*.py'):
 t=p.read_text(encoding='utf-8',errors='replace');a=re.search(r"src\s*=\s*r?(['\"])(.*?\.glb)\1",t,re.I);b=re.search(r"out\s*=\s*pathlib\.Path\(r?['\"]([^'\"]+)['\"]\)",t,re.I)
 if a and b:source.setdefault(str(Path(b.group(1))).casefold(),set()).add(str(Path(a.group(2)).stem))
index=collections.defaultdict(list)
for p in WORK.rglob('receipt.json'):
 try:
  d=json.loads(p.read_text(encoding='utf-8'));clips=d.get('clips')
  if not isinstance(clips,dict):continue
  for f in p.parent.glob('*.anim'):
   for key,action in clips.items():
    if f.stem.lower().endswith('_'+key.lower()) and isinstance(action,str):
     champs=source.get(str(p.parent).casefold(),set())
     for champ in champs:index[sha(f)].append((champ,action,str(p),str(f)))
 except (OSError,ValueError):continue
# The repaired Garen clips are postprocessed from the original conversion;
# they do not come from an ordinary one-step exporter.
repair=WORK/'garen_two_bone_install_candidate'/'receipt.json'
if repair.is_file():
 data=json.loads(repair.read_text(encoding='utf-8'))
 for key,action in data['clips'].items():
  clip=repair.parent/f'DEM_garen_{key}.anim'
  if not clip.is_file() or sha(clip)!=data['sha256'][clip.name]:
   raise SystemExit(f'Garen repair receipt does not match {clip}')
  index[sha(clip)].append(('Garen',action,str(repair),str(clip)))
# Darius is likewise postprocessed, with four scalar weapon bones.
repair_darius=WORK/'darius_four_bone_install_candidate'/'receipt.json'
if repair_darius.is_file():
 data=json.loads(repair_darius.read_text(encoding='utf-8'))
 for key,action in data['clips'].items():
  clip=repair_darius.parent/f'NOX_darius_{key}.anim'
  if not clip.is_file() or sha(clip)!=data['sha256'][clip.name]:
   raise SystemExit(f'Darius repair receipt does not match {clip}')
  index[sha(clip)].append(('Darius',action,str(repair_darius),str(clip)))
legacy=ROOT/'documentation/Runeterra Character Catalog - legacy clip provenance.csv'
with legacy.open(encoding='utf-8',newline='') as f:
 for r in csv.DictReader(f):
  index[r['clip_sha256']].append(('legacy:'+r['package'],r['source_action'],r['receipt'],r['clip']))
scales={}
with (ROOT/'documentation/Runeterra Character Catalog - source nonuniform animation scales.csv').open(encoding='utf-8',newline='') as f:
 for r in csv.DictReader(f):scales[(r['champion'].casefold(),r['animation'])]=r
rows=[]
for folder in sorted((ROOT/'gfx/models/units').iterdir()):
 if not folder.is_dir():continue
 meshes=list(folder.glob('*.mesh'))
 if len(meshes)!=1:continue
 try:
  root=read_meshfile(str(meshes[0]));skeleton=list(next(root.iter('skeleton')))
  bones={x.tag for x in skeleton};ids={x.tag:x.attrib['ix'][0] for x in skeleton};parents={x.attrib['ix'][0]:x.attrib.get('pa',[None])[0] for x in skeleton}
  vertex_influences=[]
  for part in root.iter('mesh'):
   skin=part.find('skin')
   if skin is None:continue
   indices=skin.attrib.get('ix',[]);weights=skin.attrib.get('w',[]);slots=skin.attrib.get('bones',[0])[0]
   if not slots or len(indices)!=len(weights) or len(indices)%slots:raise ValueError(f'invalid skin in {meshes[0]}')
   for i in range(0,len(indices),slots):vertex_influences.append({j for j,w in zip(indices[i:i+slots],weights[i:i+slots]) if w>1e-7})
 except (OSError,StopIteration):continue
 for anim in sorted(folder.glob('*.anim')):
  matches=index.get(sha(anim),[]);pairs=sorted({(x[0],x[1]) for x in matches});found=[];missing=[];no_scale=[];affected_names=set()
  for champ,action in pairs:
   for component in action.split(' + '):
    r=scales.get((champ.casefold(),component))
    if r is None:missing.append(f'{champ}:{component}');continue
    if int(r['scale_channels'])==0:no_scale.append(f'{champ}:{component}')
    affected=set(filter(None,r['affected_nodes'].split('; ')));retained=sorted(affected & bones)
    if retained:
     affected_names.update(retained);found.append(f'{champ}:{component} [{", ".join(retained)}]')
  affected_ids={ids[n] for n in affected_names};descendants=set(affected_ids)
  for bone_id in parents:
   current=bone_id;seen=set()
   while current is not None and current not in seen:
    if current in affected_ids:descendants.add(bone_id);break
    seen.add(current);current=parents.get(current)
  direct=sum(bool(influences & affected_ids) for influences in vertex_influences)
  inherited=sum(bool(influences & descendants) for influences in vertex_influences)
  rows.append({'package':folder.name,'animation':str(anim.relative_to(ROOT)).replace('\\','/'),'animation_sha256':sha(anim),'mesh_sha256':sha(meshes[0]),'candidate_sources':'; '.join(f'{c}:{a}' for c,a in pairs),'candidate_receipts':'; '.join(sorted({x[2] for x in matches})),'retained_nonuniform_nodes':'; '.join(found),'direct_weighted_vertices':direct if affected_names else '', 'descendant_weighted_vertices':inherited if affected_names else '', 'no_scale_channels':'; '.join(no_scale),'inventory_unmatched':'; '.join(missing),'interpretation':('Darius four-bone repair: source scale is represented by four uniform bones; native behavior unverified' if any(x[2].endswith('darius_four_bone_install_candidate\\receipt.json') for x in matches) else 'Garen two-bone repair: source scale is represented by paired uniform bones; native behavior unverified' if any(x[2].endswith('garen_two_bone_install_candidate\\receipt.json') for x in matches) else 'source key and retained bone match only; deformation and engine behavior unverified' if pairs else 'candidate receipt/source mapping not established')})
out=ROOT/'documentation/Runeterra Character Catalog - converted clip scale leads.csv'
with out.open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]) if rows else []);w.writeheader();w.writerows(rows)
print('clips',len(rows),'matched',sum(bool(r['candidate_sources']) for r in rows),'with retained source scale leads',sum(bool(r['retained_nonuniform_nodes']) for r in rows),'no scale channels',sum(bool(r['no_scale_channels']) for r in rows),'unmatched source animation',sum(bool(r['inventory_unmatched']) for r in rows))
for r in rows:
 if r['retained_nonuniform_nodes'] and r['package'].startswith('ixt_'):print(r['package'],r['candidate_sources'],r['retained_nonuniform_nodes'])
