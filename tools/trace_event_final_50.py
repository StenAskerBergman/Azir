"""Trace every residual 50-call group through retained and replaced symbol sources."""
from pathlib import Path
import json,re,bisect,collections,hashlib
ROOT=Path.cwd();OUT=ROOT/'documentation/completion-audit';BASE=Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV');WS=Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
dis=json.loads((OUT/'event-379-dispositions.json').read_text(encoding='utf-8'));baseline=json.loads((OUT/'event-379-baseline.json').read_text(encoding='utf-8'));source=json.loads((OUT/'evidence.json').read_text(encoding='utf-8'))
# This report follows the original 50 cases. The logical-operator correction
# uncovered a separate cohort documented in event-live.md.
original = {8,9,10,11,28,33,34,35,36,85,115,116,153,249,*range(278,290),
            299,300,315,318,*range(323,333),354,356,357,358,362,363,364,367,368,371}
rows=[r for r in dis['rows'] if r['baseline_number'] in original];assert len(rows)==50
roots={r['root'] for r in rows}
extra={'CHI_needed_for_burma_road','CHI_needed_for_ledo_road','CHI_needed_for_hanoi_route','CHI_needed_for_the_hump','SOV_political_influence_americas_flag','FIN_pact_for_continuation_war_flag','SMB_organization_of_american_states_member','SIA_plaek_phibunsongkhram','SIA_phraya_songsuradet'}
terms=roots|extra;pattern=re.compile(r'\b('+'|'.join(map(re.escape,sorted(terms,key=len,reverse=True)))+r')\b');refs=collections.defaultdict(list);templates=[];scanned=collections.Counter();paths={}
replacements=source['summary']['replacement_paths']+re.findall(r'replace_path\s*=\s*"([^"]+)"',(WS/'descriptor.mod').read_text(encoding='utf-8-sig'))
for r in source['files']:
 if r['path'].split('/')[0] in ('common','events','history','interface'):
  layer=ROOT if r['layer']=='Azir' else WS;paths[layer/r['path']]=('effective',r['path'])
effective_paths={r['path'] for r in source['files']}
for folder in ('common','events','history','interface','dlc','integrated_dlc'):
 for p in (BASE/folder).rglob('*'):
  if not p.is_file() or p.suffix.lower() not in ('.txt','.gui','.gfx','.lua'):continue
  rel=p.relative_to(BASE).as_posix();logical=rel
  for marker in ('/common/','/events/','/history/','/interface/'):
   if marker in '/'+rel and folder in ('dlc','integrated_dlc'):logical=rel[rel.index(marker)+1:] if marker in rel else rel
  replaced=any(logical==x or logical.startswith(x+'/') for x in replacements)
  overridden=logical in effective_paths
  paths[p]=('excluded' if replaced or overridden else 'effective',logical)
for p,(state,logical) in paths.items():
 text=p.read_text(encoding='utf-8-sig',errors='replace');text=re.sub(r'#[^\n]*','',text);scanned[state]+=1
 lines=[m.start() for m in re.finditer('\n',text)]; split_lines=text.splitlines()
 for m in pattern.finditer(text):
  line=bisect.bisect_right(lines,m.start())+1;context=split_lines[line-1].strip()
  refs[m[0]].append({'file':p.as_posix(),'logical':logical,'load':state,'line':line,'context':context})
 for m in re.finditer(r'([\w]*\$[A-Za-z_][\w]*\$[\w$]*)\s*=',text):
  candidate=m[1];regex='^'+re.sub(r'\\\$[A-Za-z_][\w]*\\\$', '.+',re.escape(candidate))+'$'
  matches=[root for root in roots if re.fullmatch(regex,root)]
  if matches:templates.append({'file':p.as_posix(),'load':state,'line':bisect.bisect_right(lines,m.start())+1,'template':candidate,'matching_roots':matches})
groups=[]
for (file,root),items in __import__('itertools').groupby(sorted(rows,key=lambda r:(r['file'],r['root'])),key=lambda r:(r['file'],r['root'])):
 items=list(items);effective=[r for r in refs[root] if r['load']=='effective'];excluded=[r for r in refs[root] if r['load']=='excluded']
 if root.startswith('GER_') and root.endswith('_influence'):finding='Idea on-expiry/on-removal hook. No literal grant was found in the prior retained-script caller scan. Exact symbol occurrences and excluded WWII consumers are listed here; a runtime or dynamically constructed grant is required before this callback can fire.'
 elif root=='idea_SIA_sold_privy_purse_lands':finding='Siam-only allowed gate blocks ordinary selection in the 990 opening. A forced scripted grant can bypass selection, so acquisition must be established before changing its expiry callback.'
 elif file.endswith('03_wtt_on_actions.txt'):finding='Road hook requires a CHI_needed_for_* state flag and positive road-level variable. Those markers have no literal producer in the inspected Runeterra scripts. WWII focus/event producers are removed by replacement; saved or dynamically assigned markers are the precise remaining activation condition.'
 elif root=='on_ruling_party_change':finding='Dispatch requires SOV_political_influence_americas_flag, fascist government, a South American capital and no faction. The exact flag producer must be established in retained content before restoring this Soviet political event.'
 elif root=='on_capitulation_immediate':finding='The first dispatch requires FIN_pact_for_continuation_war_flag on the capitulating country. Only the second needs another flagged country. No literal Runeterra producer was found.'
 elif root=='on_declare_war':finding='Both sides must hold SMB_organization_of_american_states_member. The retained root can run for Runeterra, but the idea grant/organization producer requires proof. Restoring Brazilian diplomacy without that producer would introduce unapproved content.'
 elif root=='on_civil_war_end':finding='The winner and loser must have the two specified Siam leaders. Runeterra starting histories recruit neither. A future named-character transfer or Siam activation is required. Character role changes require the lore workflow and author scope.'
 elif file.startswith('common/operations/'):finding='Operation allowed gate names original_tag SOV and its visible block is always=no. The opening has no SOV country. A script-forced operation would require an explicit launch producer; hidden visibility alone is not proof against forced activation.'
 elif file.startswith('common/raids/'):finding='Raid allowed gate requires INS or AST, absent from the opening, plus the corresponding DLC. The INS visible block also contains always=no. Replaced WWII campaigns normally provide its flags/event targets; a retained or forced launch producer would be required.'
 elif root=='JAP_add_influential_imperial_faction':finding='Indirect calls reach Japan influence/political GUI helpers. Their permitted country context and faction-state variables are the remaining activation requirements. A name match or installed DLC alone does not establish a Runeterra entry.'
 elif root.startswith('SWI_on_'):finding='Triggered by on_add/on_remove callbacks on Swiss councilor character roles. Exact character file occurrences are listed. No Runeterra starting history recruits those councilors. A later transfer/recruitment or SWI activation would be required; preserve existing character scope.'
 else:finding='Named effect has no retained literal engine entry in the earlier reverse graph. Full-symbol and parameter-value occurrences are enumerated here, including excluded base/DLC sources. Restoring a missing event requires a retained call or a demonstrated dynamic expansion.'
 groups.append({'group':len(groups)+1,'caller_file':file,'caller_root':root,'baseline_keys':[r['baseline_key'] for r in items],'missing_targets':sorted({r['target'] for r in items}),'calls':[{'line':r['baseline_line'],'target':r['target'],'key':r['baseline_key']} for r in items],'effective_symbol_occurrences':effective,'excluded_symbol_occurrences':excluded,'dynamic_key_templates':[t for t in templates if root in t['matching_roots']],'finding':finding,'disposition':'Retain conditional compatibility content; no additional confirmed Runeterra break established','remaining_proof':'Demonstrate the specified dynamic producer or permitted activation in an approved campaign before restoration.'})
result={'baseline_cases':50,'group_count':len(groups),'source_files_scanned':dict(scanned),'groups':groups,'marker_occurrences':{key:refs[key] for key in extra},'dynamic_key_templates':templates,'ptt':'Natural 90% resistance uprising check queued for the next suitable campaign; native result pending.'}
(OUT/'event-final-50.json').write_bytes(json.dumps(result,indent=2).encode('utf-8'))
lines=['# Final trace of the 29 conditional and 21 no-literal-entry cases','', 'Every one of the 50 stable baseline keys is assigned to an itemized caller group below. The source index scans retained and replaced base/DLC/local common, event, history and interface text, including whole-symbol parameter values and dynamic key templates. Installed DLC cannot restore files hidden by replace_path. A missing literal producer establishes a source limitation; it does not prove that a saved or dynamically created marker can never exist.','',f'Groups {len(groups)}. Calls 50. Source files scanned {dict(scanned)}.','', 'PTT has queued the natural 90% resistance uprising check for the next suitable campaign. Native scope, state transfer, uprising war and reload results remain pending.','']
for g in groups:
 lines += [f"## {g['group']}. {g['caller_root']}",'',f"Caller [{g['caller_file']}](<{(ROOT/g['caller_file']).as_posix()}>). Missing targets {', '.join('`'+x+'`' for x in g['missing_targets'])}.",'',g['finding'],'',g['remaining_proof'],'','| Baseline key | Caller line | Missing target |','| --- | --- | --- |']
 lines += [f"| {r['key']} | {r['line']} | {r['target']} |" for r in g['calls']]
 lines += ['',f"Retained symbol occurrences {len(g['effective_symbol_occurrences'])}; excluded source occurrences {len(g['excluded_symbol_occurrences'])}; matching dynamic key templates {len(g['dynamic_key_templates'])}.",'']
 for r in g['effective_symbol_occurrences'][:12]:lines.append(f"- [{r['logical']}](<{r['file']}:{r['line']}>) `{r['context'].replace('`','')}`")
 lines += ['']
lines += ['All occurrences, including excluded WWII callers, marker producers and template matches, remain in [the complete evidence](event-final-50.json). No gameplay repair was selected from an unproven activation.']
(OUT/'event-final-50.md').write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
print('Traced',len(groups),'groups /',sum(len(g['calls']) for g in groups),'calls; file scans',dict(scanned))
