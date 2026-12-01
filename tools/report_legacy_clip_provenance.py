"""Verify source-action receipts for the pre-existing Azir and sand-soldier clips."""
import csv,hashlib,json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
CONV=Path('E:/Downloads/Azir-HOI4-conversion')
PACKAGES=(('shurima_azir_champion','SHU_azir',CONV/'azir-runtime',CONV/'khada-azir/azir-editable.glb',CONV/'export_azir.py'),('shurima_sand_soldier','SHU_sand_soldier',CONV/'soldier',Path('E:/Downloads/League Universe/Loose Files from Downloads/azir.glb'),CONV/'export_soldier.py'))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def actions(p):
 with p.open('rb') as f:
  magic,version,total=struct.unpack('<4sII',f.read(12));size,typ=struct.unpack('<II',f.read(8))
  if magic!=b'glTF' or version!=2 or typ!=0x4e4f534a:raise ValueError(f'Invalid GLB: {p}')
  return {x.get('name','') for x in json.loads(f.read(size)).get('animations',[])}
def main():
 rows=[]
 for folder,prefix,candidate,source,script in PACKAGES:
  receipt=candidate/'receipt.json';data=json.loads(receipt.read_text(encoding='utf-8'));available=actions(source) if source.is_file() else set()
  for key,entry in sorted(data.items()):
   live=ROOT/'gfx/models/units'/folder/f'{prefix}_{key}.anim';prior=candidate/live.name
   if not live.is_file() or not prior.is_file() or digest(live)!=digest(prior):raise SystemExit(f'Animation does not match receipt candidate: {live}')
   if source.is_file() and entry['source'] not in available:raise SystemExit(f'Source action missing: {source} {entry["source"]}')
   rows.append({'package':folder,'clip':str(live.relative_to(ROOT)).replace('\\','/'),'clip_sha256':digest(live),'source_action':entry['source'],'source_glb':str(source),'source_sha256':digest(source) if source.is_file() else 'missing','receipt':str(receipt),'receipt_sha256':digest(receipt),'export_script':str(script),'script_sha256':digest(script),'status':'byte-matched recorded export; exact source action confirmed' if source.is_file() else 'byte-matched recorded export; original source GLB missing'})
 stage=Path('E:/Downloads/Azir-Void-Roster-Expansion');script=stage/'export.py'
 for name in ('remora','kogmaw','chogath','kaisa','jax','zilean'):
  candidate=stage/name/'runtime';source=stage/name/'model.glb';available=actions(source)
  for key in ('idle','move','attack','death'):
   matching=[a for a in available if a.lower().removesuffix('.anm')==key]
   if len(matching)!=1:raise SystemExit(f'Non-unique source action for {name} {key}: {matching}')
   live=ROOT/'gfx/models/units'/f'voi_{name}'/f'VOI_{name}_{key}.anim';prior=candidate/live.name
   if not prior.is_file() or not live.is_file() or digest(live)!=digest(prior):raise SystemExit(f'Candidate differs: {live}')
   rows.append({'package':f'voi_{name}','clip':str(live.relative_to(ROOT)).replace('\\','/'),'clip_sha256':digest(live),'source_action':matching[0],'source_glb':str(source),'source_sha256':digest(source),'receipt':'export.py action matching rule; no separate receipt','receipt_sha256':'','export_script':str(script),'script_sha256':digest(script),'status':'byte-matched staged export and unique action by exporter rule'})
 extra=(
  ('belveth','BelVeth','belveth/model.glb','belveth/runtime',{'idle':'idle','move':'move','attack':'attack','death':'death'},'normalized'),
  ('reksai','RekSai','reksai.glb','runtime',{'idle':'reksai_idle01','move':'reksai_run_burrowed','attack':'reksai_attack1','death':'reksai_death'},'contains'),
  ('voidling','Voidling','voidling.glb','runtime',{'idle':'idle1','move':'run','attack':'attack1','death':'death'},'contains'),
  ('herald','Rift-Herald','herald.glb','runtime',{'idle':'sru_riftherald_idle','move':'sru_riftherald_run','attack':'sru_riftherald_attack1','siege':'sru_riftherald_towerattack_loop_attack','death':'sru_riftherald_death'},'equals'),
 )
 for name,project,glb,runtime,states,rule in extra:
  stage=Path(f'E:/Downloads/Azir-{project}-Playtest');script=stage/'export.py';source=stage/glb;available=actions(source);candidate=stage/runtime
  folder='voi_rift_herald' if name=='herald' else f'voi_{name}'
  for key,stem in states.items():
   matching=[a for a in available if (a.lower().removesuffix('.anm')==stem if rule=='normalized' else stem in a.lower() if rule=='contains' else a.lower()==stem)]
   if len(matching)!=1:raise SystemExit(f'Non-unique source action for {name} {key}: {matching}')
   live=ROOT/'gfx/models/units'/folder/f'VOI_{name}_{key}.anim';prior=candidate/live.name
   if not live.is_file() or not prior.is_file() or digest(live)!=digest(prior):raise SystemExit(f'Candidate differs: {live}')
   rows.append({'package':folder,'clip':str(live.relative_to(ROOT)).replace('\\','/'),'clip_sha256':digest(live),'source_action':matching[0],'source_glb':str(source),'source_sha256':digest(source),'receipt':'export.py action matching rule; no separate receipt','receipt_sha256':'','export_script':str(script),'script_sha256':digest(script),'status':'byte-matched staged export and unique action by exporter rule'})
 out=ROOT/'documentation/Runeterra Character Catalog - legacy clip provenance.csv'
 with out.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print(f'{len(rows)} legacy clip/action mappings checked; source availability and runtime limitations recorded')
if __name__=='__main__':main()
