"""Render a country-prefix view of registered champion models and source consumers.

A filename/tag association is not evidence of country allegiance, recruitment,
route reachability, model quality or engine behavior. Refreshed inventories and
actual scripts are inputs; conditional and dynamically constructed links can be
missed. Run with --check to verify report freshness.
"""
import argparse,csv,hashlib,re
from collections import defaultdict
from pathlib import Path
from check_champion_asset_packages import PACKAGES,ROOT
from catalog_existing_unit_graphics import STEMS
from validate_hoi4_mod import strip_comments
from check_champion_formation_links import direct_blocks
DOC=ROOT/'documentation'
USAGE=DOC/'Runeterra Character Catalog - champion model usage.csv'
MANIFEST=DOC/'Runeterra Character Catalog - converted asset manifest.csv'
EXISTING=DOC/'Runeterra Character Catalog - existing unit graphics.csv'
OUT=DOC/'Runeterra Character Catalog - models by country prefix.md'

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def render():
 with USAGE.open(encoding='utf-8-sig',newline='') as f:usage=list(csv.DictReader(f))
 associations=defaultdict(set)
 for row in usage:
  for entry in row['registered_package_leads'].split(' | '):
   if entry.startswith('converted: '):associations[entry.removeprefix('converted: ')].add(row['champion'])
 associations['DEM_valor'].add('Valor (Quinn companion)')
 associations['ION_rhaast']={'Rhaast (Kayn GLB Slayer form)'}
 sources=[]
 for folder in ('common/decisions','common/scripted_effects','common/national_focus','common/on_actions','common/units','events','history/units'):
  for path in sorted((ROOT/folder).glob('*.txt')):
   if path.stem.casefold().endswith('_debug'):continue
   sources.append((path.relative_to(ROOT).as_posix(),strip_comments(path.read_text(encoding='utf-8-sig',errors='replace'))))
 attachments=[];mesh_entities=defaultdict(set)
 for p in sorted((ROOT/'gfx/entities').glob('*.asset')):
  text=strip_comments(p.read_text(encoding='utf-8-sig',errors='replace'))
  for kind,body in direct_blocks(text):
   if kind!='entity':continue
   name=re.search(r'\bname\s*=\s*"?([^"\s}]+)',body)
   mesh=re.search(r'\bpdxmesh\s*=\s*"?([^"\s}]+)',body)
   if name and mesh:mesh_entities[mesh.group(1)].add(name.group(1))
  for block in re.findall(r'\battach\s*=\s*\{([^{}]*)\}',text):
   for target in re.findall(r'\b(?!name\b)[A-Za-z_][A-Za-z0-9_]*\s*=\s*"([^"]+)"',block):attachments.append((target,p.relative_to(ROOT).as_posix()))
 groups=defaultdict(list)
 for pkg,asset in sorted(PACKAGES.items()):
  entity_file=ROOT/'gfx/entities'/f'{asset}.asset';text=strip_comments(entity_file.read_text(encoding='utf-8-sig'));expected=pkg+'_champion_entity'
  entities=re.findall(r'\bentity\s*=\s*\{\s*name\s*=\s*"?([^"\s}]+)',text)
  if expected not in entities:raise ValueError(f'{pkg}: expected entity absent in {entity_file}')
  refs=[]
  for path,content in sources:
   if re.search(r'\boverride_model\s*=\s*"?'+re.escape(expected)+r'"?(?=\s|}|$)',content):refs.append(path)
  refs += ['attachment: '+p for target,p in attachments if target==expected]
  mesh=re.search(r'\bpdxmesh\s*=\s*"?([^"\s}]+)',text)
  if mesh:
   for alias in sorted(mesh_entities[mesh.group(1)]-{expected}):
    refs += ['shared mesh via '+alias+'; attachment: '+p for target,p in attachments if target==alias]
    for path,content in sources:
     if re.search(r'\boverride_model\s*=\s*"?'+re.escape(alias)+r'"?(?=\s|}|$)',content):
      refs.append('shared mesh via '+alias+'; '+path)
  names=sorted(associations.get(pkg,[]));groups[pkg.split('_',1)[0]].append((pkg,', '.join(names) if names else 'Name association unreviewed',expected,sorted(set(refs))))
 legacy_names={'shurima_azir_champion':'Azir','shurima_sand_soldier':'Shuriman sand soldier (generic)',
               'voi_voidling':'Voidling (generic)','voi_reksai':"Rek'Sai",'voi_rift_herald':'Rift Herald',
               'voi_roster_belveth':"Bel'Veth",'voi_roster_remora':'Remora',
               'voi_roster_kogmaw':"Kog'Maw",'voi_roster_chogath':"Cho'Gath",
               'voi_roster_kaisa':"Kai'Sa",'voi_roster_jax':'Jax','voi_roster_zilean':'Zilean'}
 for stem in STEMS:
  path=ROOT/'gfx/entities'/f'{stem}.asset';text=strip_comments(path.read_text(encoding='utf-8-sig'))
  entities=re.findall(r'\bentity\s*=\s*\{\s*name\s*=\s*"?([^"\s}]+)',text)
  if len(entities)!=1:raise ValueError(f'{stem}: expected one entity, got {entities}')
  entity=entities[0];tag=entity.split('_',1)[0];refs=[]
  for source,content in sources:
   if re.search(r'\boverride_model\s*=\s*"?'+re.escape(entity)+r'"?(?=\s|}|$)',content):refs.append(source)
   sprite=entity.removesuffix('_entity')
   if source.startswith('common/units/') and re.search(r'\bsprite\s*=\s*"?'+re.escape(sprite)+r'"?(?=\s|}|$)',content):refs.append('unit sprite: '+source)
  refs += ['attachment: '+p for target,p in attachments if target==entity]
  groups[tag].append((stem+' (legacy)',legacy_names[stem],entity,sorted(set(refs))))
 lines=['# Registered champion models by country prefix','',
 'Generated view of the current local converted and selected older packages and non-debug source references. Shared-mesh references identify a different entity using the same mesh; they do not prove identical entity settings or appearance. The prefix is an asset identifier, not proof of faction allegiance. A script reference does not establish reachable recruitment, complete animation, an active playset or native behavior. Unscanned layers and dynamic references may exist.','',
 f'Converted manifest SHA-256: `{digest(MANIFEST)}`  ',f'Existing-unit manifest SHA-256: `{digest(EXISTING)}`  ',f'Model usage SHA-256: `{digest(USAGE)}`','',
 'Refresh with `python -B tools/render_champion_country_models.py`; validate freshness with `--check`. Generic or culture-selected entities may have no literal consumer in these locations.','']
 for tag,rows in sorted(groups.items()):
  lines += [f'## {tag}','','| Asset package | Source name lead | Registered entity | Exact scanned consumer |','| --- | --- | --- | --- |']
  for pkg,name,entity,refs in rows:
   detail='<br>'.join(refs) if refs else 'None found in scanned local scripts or attachments'
   lines.append(f'| `{pkg}` | {name} | `{entity}` | {detail} |')
  lines.append('')
 return '\n'.join(lines)

def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args();text=render()
 if args.check:
  if not OUT.is_file() or OUT.read_text(encoding='utf-8')!=text:raise SystemExit('Country-prefix model view is stale')
  print('Country-prefix model view matches current inputs; runtime is not verified')
 else:OUT.write_text(text,encoding='utf-8');print(f'Wrote {OUT}; prefixes and references are leads only')
if __name__=='__main__':main()
