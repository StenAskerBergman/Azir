"""Whole focus graph and script reference evidence, including joint focus nodes."""
from pathlib import Path
import json,re,collections
source=Path('tools/audit_completion_semantics.py').read_text(encoding='utf-8')
exec(source[:source.index('allids=set(focuses)')])
base=Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
base_ast={}
workshop_descriptor=Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701/descriptor.mod').read_text(encoding='utf-8-sig')
base_replacements=re.findall(r'replace_path\s*=\s*"([^"]+)"',workshop_descriptor)+data['summary']['replacement_paths']
for folder in ['common/ideas','common/scripted_effects','common/scripted_triggers','common/characters','events']:
 for p in (base/folder).rglob('*.txt'):
  rel=p.relative_to(base).as_posix()
  if rel in ast or any(rel==folder or rel.startswith(folder+'/') for folder in base_replacements):continue
  base_ast[p.as_posix()]=parse(p.read_text(encoding='utf-8-sig',errors='replace'))
focusgraph={};shared=set()
for fid,f in focuses.items():
 ns=f['nodes'];groups=[[v for k,v,l in group if k=='focus'] for group in values(ns,'prerequisite') if isinstance(group,list)]
 exclusions=[v for group in values(ns,'mutually_exclusive') if isinstance(group,list) for k,v,l in group if k=='focus']
 focusgraph[fid]={'file':f['file'],'line':f['line'],'groups':groups,'exclusions':exclusions,'available':values(ns,'available'),'allow_branch':values(ns,'allow_branch'),'empty_reward':not any(isinstance(v,list) and v for v in values(ns,'completion_reward'))}
 if f['shared']:shared.add(fid)
children=collections.defaultdict(set)
for fid,g in focusgraph.items():
 for group in g['groups']:
  for parent in group:children[parent].add(fid)
missing=[{'focus':fid,'target':parent,'file':g['file'],'line':g['line']} for fid,g in focusgraph.items() for group in g['groups'] for parent in group if parent not in focusgraph]
# Compute unavoidable prerequisite closure. OR alternatives contribute their intersection.
mandatory={fid:set() for fid in focusgraph}
for iteration in range(len(focusgraph)):
 changed=False
 for fid,g in focusgraph.items():
  ancestors=set()
  for group in g['groups']:
   choices=[mandatory[parent]|{parent} for parent in group if parent in mandatory]
   if choices:ancestors.update(set.intersection(*choices))
  if ancestors!=mandatory[fid]:mandatory[fid]=ancestors;changed=True
 if not changed:break
cycles=[fid for fid in mandatory if fid in mandatory[fid]]
conflicts=[]
for fid,ancestors in mandatory.items():
 for ancestor in ancestors:
  for excluded in focusgraph[ancestor]['exclusions']:
   if excluded in ancestors:conflicts.append({'focus':fid,'required':ancestor,'excluded_required':excluded})
def branch_truth(nodes, tag):
 values_seen=[]
 for key,value,line in nodes:
  if key=='tag' and isinstance(value,str):values_seen.append(value==tag)
  elif key in ('AND','OR','NOT') and isinstance(value,list):
   children_values=[branch_truth([child],tag) for child in value]
   if key=='OR':result=True if True in children_values else False if all(v is False for v in children_values) else None
   elif key=='NOT':result=False if False not in children_values and all(v is True for v in children_values) else True if False in children_values else None
   else:result=False if False in children_values else True if all(v is True for v in children_values) else None
   values_seen.append(result)
  else:values_seen.append(None)
 return False if False in values_seen else True if all(v is True for v in values_seen) else None

tree_rows=[]
for tree in trees:
 ns=tree['nodes'];direct={scalar(v,'id') for k,v,l in ns if k in ('focus','joint_focus') and isinstance(v,list)}
 roots={v for k,v,l in ns if k=='shared_focus' and isinstance(v,str)}
 included=set(direct)|roots;pending=list(roots)
 while pending:
  parent=pending.pop()
  for child in children[parent]&shared:
   if child not in included:included.add(child);pending.append(child)
 selector_tags={value for selector in values(ns,'country') if isinstance(selector,list) for key,value,line in walk(selector) if key in ('tag','original_tag') and isinstance(value,str)}
 excluded_branches=[]
 if len(selector_tags)==1:
  selected_tag=next(iter(selector_tags))
  excluded_branches=[fid for fid in included if fid in focusgraph and any(branch_truth(branch,selected_tag) is False for branch in focusgraph[fid]['allow_branch'] if isinstance(branch,list))]
  included.difference_update(excluded_branches)
 absent=[{'focus':fid,'group':group} for fid in included if fid in focusgraph for group in focusgraph[fid]['groups'] if group and not set(group)&included]
 reachable=set()
 for iteration in range(len(included)+1):
  new={fid for fid in included if fid in focusgraph and all(set(group)&reachable for group in focusgraph[fid]['groups'] if group)}
  if new<=reachable:break
  reachable|=new
 tree_rows.append({'id':tree['id'],'file':tree['file'],'line':tree['line'],'country_selector':values(ns,'country'),'default':values(ns,'default'),'included':sorted(included),'branch_exclusions':excluded_branches,'missing_imports':sorted(included-set(focusgraph)),'external_prerequisite_groups':absent,'graph_unreachable':sorted(included-reachable),'empty_rewards':[fid for fid in included if fid in focusgraph and focusgraph[fid]['empty_reward']]})
effect_defs={};trigger_defs={};idea_defs=set();event_defs=set()
for rel,ns in list(base_ast.items())+list(ast.items()):
 if '/scripted_effects/' in rel:
  effect_defs.update({k:rel for k,v,l in ns if isinstance(v,list)})
 if '/scripted_triggers/' in rel:
  trigger_defs.update({k:rel for k,v,l in ns if isinstance(v,list)})
 if '/characters/' in rel:
  idea_defs.update(v for k,v,l in walk(ns) if k=='idea_token' and isinstance(v,str))
 if '/ideas/' in rel:
  for k,v,l in ns:
   if k=='ideas' and isinstance(v,list):
    for category,items,line in v:
     if isinstance(items,list):idea_defs.update(k for k,v,l in items if isinstance(v,list))
 if '/events/' in '/'+rel:
  for k,v,l in ns:
   if k in ('country_event','news_event','state_event','unit_leader_event') and isinstance(v,list):event_defs.add(scalar(v,'id'))
references=[];unknown_custom=[];idea_missing=[];event_missing=[];localization_refs=[]
for rel,ns in ast.items():
 for key,value,line in walk(ns):
  if key in effect_defs or key in trigger_defs:references.append({'file':rel,'line':line,'id':key,'type':'effect' if key in effect_defs else 'trigger','definition':effect_defs.get(key) or trigger_defs.get(key)})
  elif re.match(r'^(?:rt_|RT_|SHU_|XER_|VOI_|ION_|IXT_|DEM_|MRE_|AVA_|WIN_|FRO_|URS_|PIL_|ZAU_).*_(?:effect|trigger|available|eligible)$',key):unknown_custom.append({'file':rel,'line':line,'id':key})
  if key in ('add_ideas','remove_ideas','has_idea') and isinstance(value,str) and not value.startswith(('var:','$')) and value not in idea_defs:idea_missing.append({'file':rel,'line':line,'command':key,'id':value})
  if key in ('country_event','news_event','state_event','unit_leader_event'):
   target=scalar(value,'id') if isinstance(value,list) else value
   # Event definitions themselves appear as top-level nodes and are already resolved.
   if target and target not in event_defs:event_missing.append({'file':rel,'line':line,'id':target})
  if key in ('custom_effect_tooltip','custom_trigger_tooltip','custom_cost_text') and isinstance(value,str):localization_refs.append({'file':rel,'line':line,'id':value})
localization=set()
for r in data['files']:
 if r['path'].startswith('localisation/english/'):
  root=ROOT if r['layer']=='Azir' else Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
  localization.update(re.findall(r'(?m)^\s*([^\s:#]+):\d*\s',(root/r['path']).read_text(encoding='utf-8-sig',errors='replace')))
for p in (base/'localisation/english').rglob('*.yml'):
 localization.update(re.findall(r'(?m)^\s*([^\s:#]+):\d*\s',p.read_text(encoding='utf-8-sig',errors='replace')))
loc_missing=[r for r in localization_refs if r['id'] not in localization and not r['id'].startswith(('[','$'))]
decision_defs=set()
for rel,ns in ast.items():
 if rel.startswith('common/decisions/') and '/categories/' not in rel:
  for category,items,line in ns:
   if isinstance(items,list):
    decision_defs.update(key for key,value,line in items if isinstance(value,list))
decision_calls=[]
for rel,ns in ast.items():
 for key,value,line in walk(ns):
  if key in ('activate_mission','remove_decision','unlock_decision_tooltip','has_decision','has_active_mission') and isinstance(value,str):
   decision_calls.append({'file':rel,'line':line,'command':key,'id':value,'resolved':value in decision_defs})
summary={'focus_definitions_including_joint':len(focusgraph),'trees':len(trees),'decision_definitions':len(decision_defs),'decision_call_literals':len(decision_calls),'decision_call_candidates':sum(not r['resolved'] for r in decision_calls),'shared_and_joint_definitions':len(shared),'missing_global_prerequisites':len(missing),'mandatory_cycles':len(cycles),'mandatory_exclusion_conflicts':len(conflicts),'scripted_effect_definitions':len(effect_defs),'scripted_trigger_definitions':len(trigger_defs),'resolved_custom_script_calls':len(references),'custom_name_candidates':len(unknown_custom),'idea_call_candidates':len(idea_missing),'event_call_candidates':len(event_missing),'custom_localization_references':len(localization_refs),'custom_localization_candidates':len(loc_missing)}
result={'summary':summary,'decision_calls':decision_calls,'trees':tree_rows,'focus_graph':focusgraph,'missing_prerequisites':missing,'mandatory_cycles':cycles,'mandatory_exclusion_conflicts':conflicts,'resolved_custom_calls':references,'custom_name_candidates':unknown_custom,'idea_candidates':idea_missing,'event_candidates':event_missing,'localization_candidates':loc_missing}
(OUT/'whole-graph.json').write_bytes(json.dumps(result,indent=2).encode('utf-8'))
lines=['# Whole focus graph and script reference pass','', 'Focus, shared_focus and joint_focus definitions are included. Shared imports expand through descendant shared/joint nodes. A prerequisite block is one alternative group; separate blocks are cumulative. Mandatory ancestors use the intersection across alternatives. Cycles and exclusion conflicts are reported only for unavoidable dependencies. Arbitrary available blocks, bypasses, civil-war inheritance and conditional joint membership require separate semantic or native proof.','', '| Measure | Count |','| --- | --- |']
lines += [f'| {key} | {value} |' for key,value in summary.items()]
lines += ['', '## Every tree','', '| Tree | Included nodes | Missing imports | External groups | Graph unreachable | Empty rewards |','| --- | --- | --- | --- | --- | --- |']
lines += [f"| `{t['id']}` | {len(t['included'])} | {len(t['missing_imports'])} | {len(t['external_prerequisite_groups'])} | {len(t['graph_unreachable'])} | {len(t['empty_rewards'])} |" for t in tree_rows]
lines += ['', '## Evidence boundaries by script family','', '- Tree selection records complete country-selector blocks and default flags in whole-graph.json. Native evaluation determines weighted selection and dynamic flag gates.','- Focus graphs resolve definition and import edges. Empty rewards remain candidates because transitions and marker focuses can intentionally have no direct reward.','- Decisions and event calls resolve against effective mod and base loose definitions. Scope, timers, refusal, cancellation and repeated execution require country route evidence.','- Scripted effects and triggers record exact defined calls. Unknown custom-name suffixes are candidates because engine commands and dynamically expanded names require manual classification. Macro substitution and arbitrary mod commands are outside this suffix heuristic.','- Idea checks cover scalar add/remove/has calls. Lists, swaps, traits and dynamic values require additional review.','- Localization checks cover custom effect/trigger/cost keys in English mod and base loose files. Dynamic text, language selection, archives and rendered UI remain separate evidence.','- Archive and asset resolution is recorded in archive-evidence.json. Unresolved consumer references require actual consumer and installed DLC eligibility review.','', '[Machine-readable edges, gates and candidate rows](whole-graph.json)']
(OUT/'whole-graph.md').write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
print(json.dumps(summary,indent=2))
