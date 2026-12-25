"""Reconcile every original validator finding with the effective English source stack."""
from pathlib import Path
import json,re,hashlib,subprocess,collections
ROOT=Path.cwd();OUT=ROOT/'documentation/completion-audit';BASE=Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV');WS=Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
prior=json.loads((OUT/'dependency-regression-checks.json').read_text(encoding='utf-8'));original=next(r['output'] for r in prior if r['tool']=='validate_hoi4_mod.py')
before=json.loads((OUT/'validator-98-current.json').read_text(encoding='utf-8'))['output']
issues=lambda text:[line[2:] for line in text.splitlines() if line.startswith('- ')]
old=issues(original);current_before=issues(before);assert len(old)==len(current_before)==98
signature=lambda line:re.sub(r':\d+(?=:|,|$)',':LINE',line)
assert {signature(line) for line in old}=={signature(line) for line in current_before}
paths={};descriptors=[(WS/'descriptor.mod').read_text(encoding='utf-8-sig'),(ROOT/'descriptor.mod').read_text(encoding='utf-8-sig')]
assert not any(re.search(r'replace_path\s*=\s*"localisation(?:/|\")',text) for text in descriptors)
for layer,folder in [('base',BASE),('Workshop',WS),('Azir',ROOT)]:
 for p in (folder/'localisation/english').rglob('*.yml'):
  paths[p.relative_to(folder).as_posix()]=(layer,p)
# Installed loose DLC supplies additional lower-priority localization paths.
for prefix in ('dlc','integrated_dlc'):
 for p in (BASE/prefix).rglob('*.yml'):
  logical=p.as_posix()
  marker='/localisation/english/'
  if marker in logical:
   logical='localisation/english/'+logical.split(marker,1)[1]
   paths.setdefault(logical,('DLC loose',p))
keys=collections.defaultdict(list)
for logical,(layer,p) in paths.items():
 raw=p.read_bytes();text=raw.decode('utf-8-sig')
 if not re.search(r'(?m)^\s*l_english\s*:',text):continue
 for line_no,line in enumerate(text.splitlines(),1):
  m=re.match(r'\s*([^\s:#]+):\d*\s*"(.*)"\s*$',line)
  if m:keys[m[1]].append({'file':p.as_posix(),'logical':logical,'layer':layer,'line':line_no,'value':m[2],'utf8_bom':raw.startswith(b'\xef\xbb\xbf'),'header':'l_english'})
rows=[]
for ordinal,line in enumerate(current_before,1):
 key_match=re.search(r'missing localization (\S+)$',line)
 if key_match:
  key=key_match[1];providers=[r for r in keys[key] if r['value']];assert providers,key
  assert any(r['utf8_bom'] for r in providers),key
  row={'number':ordinal,'original_finding':old[ordinal-1],'current_before':line,'kind':'Inherited localization resolved','key':key,'providers':providers,'finding':'A valid nonempty English key is present in the effective lower-layer file set. The repository validator loads local English only. No duplicate local text is required.'}
  if key in ('naval_effort_desc','doctrine_effort_desc','doctrine_effort_2_desc','fighter_focus_desc','nuclear_effort_desc'):
   replacements=[r for r in providers if r['layer']=='Azir' and '/replace/' in r['logical']]
   assert len(replacements)==1
   row['kind']='Approved English wording repair'
   row['providers']=replacements
   row['finding']='The author-approved English replacement matches the existing reward and removes the setting or reward-wording issue. Focus mechanics, names, artwork and Ixtal-specific keys retain their source definitions.'
 elif 'DEM_fordemacia' in line:
  focus=(ROOT/'common/national_focus/DEM.txt').read_text(encoding='utf-8-sig');effect=(ROOT/'common/scripted_effects/runeterra-DEM_scripted_effects.txt').read_text(encoding='utf-8-sig');events=(ROOT/'events/Demacia.txt').read_text(encoding='utf-8-sig')
  assert 'complete_national_focus = DEM_fordemacia' in effect and events.count('DEM_MRE_civil_war_setup = yes')==4
  row={'number':ordinal,'original_finding':old[ordinal-1],'current_before':line,'kind':'Intentional scripted transition retained','focus':'common/national_focus/DEM.txt:880','effect':'common/scripted_effects/runeterra-DEM_scripted_effects.txt:39','callers':'events/Demacia.txt:874,926,1077,1118','finding':'The unavailable-to-selection focus is completed by the existing civil-war setup effect, with its documented bypass and descendant progression. A direct reward is not required by the approved transition contract. Native progression remains separate evidence.'}
 else:
  assert 'duplicate localization key civilization_tech_category' in line
  row={'number':ordinal,'original_finding':old[ordinal-1],'current_before':line,'kind':'Identical duplicate repaired','canonical':'localisation/english/owb_tech_levels_l_english.yml:113','finding':'Removed the identical spare key from the creature file. The canonical Civilization text and technology-category consumers remain intact.'}
 row['stable_key']=hashlib.sha256(signature(line).encode()).hexdigest()[:16];rows.append(row)
validator=ROOT/'tools/validate_hoi4_mod.py';validator_hash=hashlib.sha256(validator.read_bytes()).hexdigest()
run=subprocess.run(['python','-B',str(validator)],capture_output=True,text=True,encoding='utf-8',errors='replace')
after=issues(run.stdout+run.stderr);assert len(after)==92
assert {signature(line) for line in after}=={signature(line) for line in current_before if 'duplicate localization key civilization_tech_category' not in line and not any(line.endswith('missing localization '+key) for key in ('naval_effort_desc','doctrine_effort_desc','doctrine_effort_2_desc','fighter_focus_desc','nuclear_effort_desc'))}
assert hashlib.sha256(validator.read_bytes()).hexdigest()==validator_hash
summary={'original':98,'before':98,'after':92,'inherited_localization':91,'approved_wording_repair':5,'intentional_transition':1,'repaired_duplicate':1,'added_findings':0,'validator_modified':False,'original_vs_before_signature_drift':0}
(OUT/'validator-98-evidence.json').write_bytes(json.dumps({'summary':summary,'findings':rows,'effective_localization_files':len(paths),'validator_sha256':validator_hash,'after_exit_code':run.returncode,'after_output':run.stdout+run.stderr},indent=2).encode('utf-8'))
lines=['# All 98 validator findings','', 'The original validator remains unchanged. This pass compares the stored original 98 findings with the current pre-repair output and resolves each against valid English localization, effective filename overrides, replacement paths and the existing Demacia transition contract. Installed DLC cannot override a file already supplied by an upper mod layer.','', '| Disposition | Count |','| --- | --- |','| Inherited English keys resolve | 91 |','| Approved English wording repairs | 5 |','| Intentional Demacia scripted transition | 1 |','| Identical duplicate removed | 1 |','', 'The original validator now reports 92 findings. Those 92 retain their scoped explanations here. All five English wording corrections were approved and implemented. Native display remains separate evidence. Native display and Demacia route outcomes remain user-run evidence.','']
for row in rows:
 lines += [f"## {row['number']}. {row['stable_key']}",'',f"`{row['current_before']}`",'',row['kind']+'. '+row['finding'],'']
 for provider in row.get('providers',[]):lines += [f"- [{provider['logical']}](<{provider['file']}:{provider['line']}>) — {provider['layer']}, UTF-8 BOM {provider['utf8_bom']}, valid l_english header, nonempty value."]
 lines += ['']
lines += ['[Full per-finding values, provenance and original validator output](validator-98-evidence.json).']
(OUT/'validator-98-evidence.md').write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
print(summary)
