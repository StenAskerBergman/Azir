"""Classify every unresolved effective event call and trace named-script entry paths."""
from pathlib import Path
import json,re,collections
source=Path('tools/audit_completion_semantics.py').read_text(encoding='utf-8')
exec(source[:source.index('allids=set(focuses)')])
graph=json.loads((OUT/'whole-graph.json').read_text(encoding='utf-8'))
landed={tag for tag,items in states.items() if items}
script_names={key for rel,ns in ast.items() if rel.startswith('common/scripted_effects/') for key,value,line in ns if isinstance(value,list)}
script_names.update(key for rel,ns in ast.items() if rel.startswith('common/scripted_triggers/') for key,value,line in ns if isinstance(value,list))
script_origins={key:(rel,line) for rel,ns in ast.items() if rel.removeprefix('base:').startswith(('common/scripted_effects/','common/scripted_triggers/')) for key,value,line in ns if isinstance(value,list)}

def label(key,value):
    if key in ('focus','shared_focus','joint_focus','focus_tree','country_event','news_event','state_event','unit_leader_event') and isinstance(value,list):
        return key+' '+scalar(value,'id')
    return key

def root_for(rel,path):
    if '/scripted_effects/' in rel or '/scripted_triggers/' in rel:
        return path[0]['key']
    if '/on_actions/' in rel:
        return next((entry['key'] for entry in path if entry['key'].startswith('on_') and entry['key']!='on_actions'),path[0]['key'])
    if '/national_focus/' in rel:
        return next((entry['label'] for entry in path if entry['key'] in ('focus','shared_focus','joint_focus')),path[0]['label'])
    if '/decisions/' in rel:
        return path[1]['label'] if len(path)>1 else path[0]['label']
    if '/ideas/' in rel and len(path)>2:
        return path[2]['label']
    if '/characters/' in rel and len(path)>1:
        return path[1]['label']
    if '/raids/' in rel and len(path)>1:
        return path[1]['label']
    return path[0]['label']

calls=[];reverse=collections.defaultdict(list);root_nodes={}

def visit(rel,nodes,path):
    for key,value,line in nodes:
        current=path+[{'key':key,'label':label(key,value),'line':line,'guards':[{'gate':name,'line':at,'nodes':guard} for name,guard,at in value if name in ('limit','allowed','available','visible','trigger','enabled','enable') and isinstance(guard,list)] if isinstance(value,list) else []}]
        if isinstance(value,list):
            root=root_for(rel,current)
            if key in ('focus','shared_focus','joint_focus') or len(current)==1 or ('/on_actions/' in rel and key.startswith('on_')) or ('/decisions/' in rel and len(current)==2) or ('/ideas/' in rel and len(current)==3) or ('/characters/' in rel and len(current)==2) or ('/raids/' in rel and len(current)==2):
                root_nodes[(rel,root)]=value
            visit(rel,value,current)
        if key in ('country_event','news_event','state_event','unit_leader_event'):
            target=scalar(value,'id') if isinstance(value,list) else value
            calls.append({'file':rel,'line':line,'id':target,'root':root_for(rel,current),'path':current,'nodes':value})
        if key in script_names and not (len(current)==1 and rel.removeprefix('base:').startswith(('common/scripted_effects/','common/scripted_triggers/'))):
            reverse[key].append({'file':rel,'line':line,'root':root_for(rel,current),'scripted_parent':current[0]['key'] if rel.removeprefix('base:').startswith(('common/scripted_effects/','common/scripted_triggers/')) else None})
for rel,ns in ast.items():visit(rel,ns,[])
# Search retained base common sources for further literal named-script callers.
base=Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
replacement=graph.get('replacement_paths',[]) or data['summary']['replacement_paths']+['common/decisions','common/bookmarks','common/ideologies','common/defines']
base_scan=0
pattern=re.compile(r'\b('+'|'.join(map(re.escape,sorted(script_names,key=len,reverse=True)))+r')\s*=')
for p in (base/'common').rglob('*.txt'):
    rel=p.relative_to(base).as_posix()
    if rel in ast or any(rel==folder or rel.startswith(folder+'/') for folder in replacement):continue
    raw=p.read_text(encoding='utf-8-sig',errors='replace')
    if not pattern.search(raw):continue
    ns=parse(raw);base_scan+=1
    visit('base:'+rel,ns,[])

indexed=collections.defaultdict(list)
for call in calls:indexed[(call['file'],call['line'],call['id'])].append(call)

def entry_paths(name):
    pending=[(name,[])];seen=set();entries=[]
    while pending:
        target,chain=pending.pop()
        if target in seen:continue
        seen.add(target)
        for incoming in reverse[target]:
            step={k:v for k,v in incoming.items() if k!='scripted_parent'}
            if incoming['scripted_parent']:
                pending.append((incoming['scripted_parent'],chain+[step]))
            else:entries.append(chain+[step])
    return entries

records=[]
for candidate in graph['event_candidates']:
    key=(candidate['file'],candidate['line'],candidate['id'])
    matches=indexed[key]
    assert len(matches)==1,(key,len(matches))
    call=matches[0];rel=call['file'];root=call['root'];nodes=root_nodes.get((rel,root),[])
    gates=[];vanilla_tags=set();active_tags=set();disabled=False
    # Keep full enclosing source blocks as evidence without claiming arbitrary condition evaluation.
    raw=texts[rel];source_lines=raw.splitlines();snippet='\n'.join(source_lines[max(0,call['line']-12):call['line']+6])
    for k,v,l in walk(nodes):
        if k in ('tag','original_tag','country_exists','exists') and isinstance(v,str) and re.fullmatch(r'[A-Z][A-Z0-9]{2}',v):
            (active_tags if v in landed else vanilla_tags).add(v)
    for k,v,l in nodes:
        if k in ('available','allowed','visible','trigger','enabled','enable') and isinstance(v,list):
            gates.append({'gate':k,'line':l,'nodes':v})
            if any(name=='always' and value=='no' for name,value,ln in v):disabled=True
    entries=entry_paths(root) if rel.removeprefix('base:').startswith(('common/scripted_effects/','common/scripted_triggers/')) else []
    if rel.startswith('common/national_focus/shurima_focus'):
        classification='Runeterra player focus'
        consequence='The focus schedules an undefined resistance event after five days. Preserve the existing author decision on the Marai outcome.'
        proof='Trace approved MAR sovereignty/resistance/cooperation result, then define the agreed counterpart or revise the caller under that decision.'
    elif rel.startswith('common/decisions/runeterra-'):
        classification='Runeterra player decision'
        consequence='The decision schedules an undefined operation/adjacency event. Its follow-on notification or outcome cannot resolve through the effective event database.'
        proof='Verify the decision gates and recipient scope, then restore the intended event from authored source or record an approved removal.'
    elif rel=='common/on_actions/00_on_actions.txt' and root=='on_border_war_lost':
        classification='Shared border-loss hook; player entry gated'
        consequence='The generic border-loss hook schedules china.14/china.16. Retained Runeterra border-conflict decisions can start a border war, but their entry flag can_do_border_clashes has no literal setter in the inspected common/history/events scripts.'
        proof='Preserve dormant scope. Decide whether border clashes belong in the release; if enabled, provide the intended loss aftermath and a supported flag producer, then check attacker and defender callbacks.'
    elif disabled:
        classification='False idea eligibility gate; script grants unresolved' if '/ideas/' in rel else 'Hidden operation root; activation unresolved'
        consequence='The root has a direct always=no eligibility or visibility gate. Scripted acquisition or activation can require separate checks, so this is not proof of permanent non-execution.'
        proof='Trace idea grants or operation activation before closing the unresolved event link. Preserve parked content.'
    elif rel.removeprefix('base:').startswith(('common/scripted_effects/','common/scripted_triggers/')):
        if not entries:
            classification='Named script without literal engine entry'
            consequence='No literal path to an engine entry was found through retained named-script callers. Macro expansion and dynamic calls remain unproven.'
            proof='Keep as dormant compatibility evidence unless dynamic or future activation establishes an entry. Review before retaining this script in release scope.'
        else:
            classification='Named script with traced engine entry'
            consequence='The named-script caller graph reaches an engine entry. Full entry gates and country activation still determine whether the missing event is dispatched.'
            proof='Follow the recorded entry chains and their gates. Restore only the event behavior required by retained playable content.'
    elif rel.startswith('common/on_actions/'):
        classification='Inherited on-action with vanilla-country context' if vanilla_tags and not active_tags else 'Inherited on-action requiring gate review'
        consequence='An enabled on-action can evaluate this branch. Country, flag, DLC and timing gates determine dispatch; replacement removes the called event definition.'
        proof='Inspect the recorded root and branch at the call line against the 990 country set, then establish whether the condition can become true in approved campaigns.'
    elif rel.startswith('events/'):
        classification='Vanilla event branch blocked in opening'
        consequence='The retained parent is election.14 with an original_tag=DEN dispatch guard, or hidden news.52/news.53 with ENG/GER/SOV existence gates and a GER dispatch scope. Those countries have no opening land in the inspected 990 history.'
        proof='Preserve inherited dormant scope. Recheck if the release activates those countries. election.14 is triggered-only; news.52/news.53 are hidden autonomous MTTH events whose country-existence prerequisites block the opening.'
    else:
        classification='Inherited object or subsystem'
        consequence='An idea, character, operation, raid, BOP or resistance hook contains the unresolved dispatch. Object activation and its country gates require review.'
        proof='Trace the object acquisition/activation and recorded gates against playable country routes. Preserve parked vanilla content until retention is decided.'
    records.append({**candidate,'class':classification,'root_entry':root,'ancestor_path':call['path'],'root_gates':gates,'root_vanilla_or_unlanded_tag_mentions':sorted(vanilla_tags),'root_landed_tag_mentions':sorted(active_tags),'literal_entry_chains':entries,'source_context':snippet,'consequence':consequence,'narrow_proof_or_repair':proof})
counts=collections.Counter(r['class'] for r in records);byid=collections.defaultdict(list)
for row in records:byid[row['id']].append(row)
summary={'call_sites':len(records),'unique_targets':len(byid),'classes':dict(counts),'retained_base_files_with_named_script_calls':base_scan}
(OUT/'event-reachability.json').write_bytes(json.dumps({'summary':summary,'calls':records,'targets':{target:{'call_count':len(items),'classes':sorted({r['class'] for r in items})} for target,items in sorted(byid.items())}},indent=2).encode('utf-8'))

def source_link(rel,line):
    if rel.startswith('base:'):return f'[{rel}](<{(base/rel[5:]).as_posix()}:{line}>)'
    return link(rel,line)
lines=['# Unresolved event calls by root entry','', f'Every one of the {len(records)} current whole-graph event candidates has a caller, enclosing root, source context, consequence and narrow next proof. Repeated targets are grouped below. Classes describe source reachability evidence. Country mentions are contextual evidence and can occur inside negative or alternative conditions. A vanilla-country context does not prove a branch permanently disabled. Direct always=no idea eligibility and operation visibility gates are grouped separately. They do not establish permanent non-execution because scripted grants or activation require further proof. Literal named-script entry tracing includes retained base common callers. Macro expansion, country activation, dynamic scopes and future states retain explicit uncertainty.','', '| Class | Call sites |','| --- | --- |']
lines += [f'| {name} | {count} |' for name,count in sorted(counts.items())]
lines += ['',f"Total {len(records)} call sites across {len(byid)} distinct targets. Retained base common files with named-script calls inspected {base_scan}.",'', '## Grouped targets','']
for target,items in sorted(byid.items()):
    lines += [f'### {target}','',f"Calls {len(items)}. Classes {', '.join(sorted({r['class'] for r in items}))}.",'']
    for row in items:
        lines += [f"- {source_link(row['file'],row['line'])} — root `{row['root_entry']}`. {' → '.join(p['label'] for p in row['ancestor_path'])}. {row['class']}."]
        if row['literal_entry_chains']:
            for chain in row['literal_entry_chains'][:8]:
                lines += ['  - Entry chain '+ ' → '.join(f"`{step['root']}` at {source_link(step['file'],step['line'])}" for step in reversed(chain))+'.']
    lines += ['',items[0]['consequence'],'',items[0]['narrow_proof_or_repair'],'']
lines += ['## Existing Runeterra decisions','', 'The two Marai calls and three Runeterra operation/adjacency calls were repaired under the recorded implementation authority. They are absent from this remaining-candidate population. VOI_banditry remains an undefined idea gate in a dormant northern-resistance decision and retains its existing scope question. See Focus and Event Dependency Repairs.md for the implemented event counterparts.','', '[Complete per-call gates, contexts and literal entry chains](event-reachability.json)']
(OUT/'event-reachability.md').write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
print(json.dumps(summary,indent=2))
