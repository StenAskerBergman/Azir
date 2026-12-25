"""Reconcile the fixed 379-call baseline with current source and proved opening guards."""
from pathlib import Path
import json,re,hashlib,collections
ROOT=Path.cwd();OUT=ROOT/'documentation/completion-audit'
base=json.loads((OUT/'event-379-baseline.json').read_text(encoding='utf-8'))
focuses=set(json.loads((OUT/'whole-graph.json').read_text(encoding='utf-8'))['focus_graph'])
sem=json.loads((OUT/'semantic-evidence.json').read_text(encoding='utf-8'))
landed={o['tag'] for o in sem['openings'] if o['owned_states']}

def country_scope(key):
    # NOR is Norway here. AND and NOT are logical operators, never tag scopes.
    return key not in ('AND', 'NOT') and re.fullmatch('[A-Z][A-Z0-9]{2}', key)

def truth(nodes):
    results=[];reasons=[]
    for key,value,line in nodes:
        value_result=None;reason=None
        if key=='always':value_result=value=='yes';reason=f'always={value} at {line}'
        elif key=='has_completed_focus' and isinstance(value,str) and value not in focuses:
            value_result=False;reason=f'undefined focus {value} at {line}'
        elif key in ('tag','original_tag','country_exists','exists') and isinstance(value,str) and re.fullmatch('[A-Z][A-Z0-9]{2}',value) and value not in landed:
            value_result=False;reason=f'{key}={value} has no opening landed country at {line}'
        elif isinstance(value,list) and country_scope(key) and key not in landed:
            value_result=False;reason=f'country trigger scope {key} has no opening land at {line}'
        elif key in ('has_war_with','is_subject_of','is_puppet_of','has_border_war_with') and isinstance(value,str) and re.fullmatch('[A-Z][A-Z0-9]{2}',value) and value not in landed:
            value_result=False;reason=f'{key} target {value} has no opening land at {line}'
        elif key in ('AND','OR','NOT') and isinstance(value,list):
            child_results=[truth([n]) for n in value];vals=[v[0] for v in child_results]
            if key=='OR':value_result=True if True in vals else False if all(v is False for v in vals) else None
            else:
                value_result=False if False in vals else True if all(v is True for v in vals) else None
                if key=='NOT' and value_result is not None:value_result=not value_result
            if value_result is False:reason=f'{key} condition false: '+', '.join(why for val,why in child_results if why)
        elif isinstance(value,list) and (key in ('ROOT','FROM','PREV','owner','controller','overlord','capital_scope') or key.startswith('any_')):
            child_value,child_reason=truth(value)
            if child_value is False:value_result=False;reason=f'{key} predicate cannot match opening scope: {child_reason}'
        results.append(value_result)
        if reason:reasons.append(reason)
    answer=False if False in results else True if all(v is True for v in results) else None
    return answer,'; '.join(reasons)

assert truth([('NOT',[('always','no',1)],1)])[0] is True
assert truth([('AND',[('always','yes',1),('unknown','yes',2)],1)])[0] is None
assert truth([('OR',[('always','no',1),('always','yes',2)],1)])[0] is True
records=[]
for ordinal,row in enumerate(base['calls'],1):
    identity='|'.join([row['file'],str(row['line']),row['id']])
    stable=hashlib.sha256(identity.encode()).hexdigest()[:16]
    path=ROOT/row['file'];raw=path.read_text(encoding='utf-8-sig');lines=raw.splitlines()
    same_line=1<=row['line']<=len(lines) and row['id'] in '\n'.join(lines[row['line']-1:row['line']+3])
    blockers=[]
    for ancestor in row['ancestor_path']:
        key=ancestor['key']
        if country_scope(key) and key not in landed:blockers.append(f'country scope {key} has no opening land at {ancestor["line"]}')
        match=re.fullmatch(r'on_(?:daily|weekly|monthly|yearly)_([A-Z0-9]{3})',key)
        if match and match[1] not in landed:blockers.append(f'country-specific pulse {key} names an absent opening country')
        for guard in ancestor.get('guards',[]):
            # Eligibility/visibility is not proof against scripted idea grants.
            if guard['gate']!='limit':continue
            result,reason=truth(guard['nodes'])
            if result is False:blockers.append(reason)
    chains=row['literal_entry_chains']
    if chains:
        chain_blockers=[]
        for chain in chains:
            blocked=[step['root'] for step in chain if re.fullmatch(r'on_(?:daily|weekly|monthly|yearly)_[A-Z0-9]{3}',step['root']) and step['root'].rsplit('_',1)[1] not in landed]
            chain_blockers.append(blocked)
        if all(chain_blockers):blockers.append('every retained literal entry chain passes through an absent-country pulse: '+', '.join(sorted({name for names in chain_blockers for name in names})))
    if row['id']=='occupied_countries.2':
        status='Repaired generic resistance uprising';proof='Restored the exact installed event block; resistance_90 is a generic retained engine entry and has no Runeterra country restriction.'
    elif row['class']=='Shared border-loss hook; player entry gated':
        status='Removed obsolete callback under author decision';proof='Author chose dormant clashes and removal of only china.14/china.16 callbacks on 18 December. Those two lines are removed, with every other on-action byte preserved.'
    elif blockers:
        status='Opening branch blocked by source guard';proof=' | '.join(dict.fromkeys(blockers))
    elif row['class']=='Vanilla event branch blocked in opening':
        status='Vanilla parent/response blocked at opening';proof='election.14 dispatch requires DEN original tag; hidden news.52/.53 require ENG/GER/SOV existence. No matching opening country is landed.'
    elif row['class']=='Named script without literal engine entry':
        status='No literal retained entry; dynamic activation unproven';proof='The prior complete named-script reverse scan found no retained literal engine entry, including 34 retained base caller files. Preserve until macro or activation evidence establishes a caller.'
    elif row['class']=='False idea eligibility gate; script grants unresolved':
        status='Script-granted object activation requires proof';proof='allowed=no prevents selection but does not forbid scripted grants. The object and missing event remain compatibility candidates pending acquisition/activation proof.'
    else:
        status='Conditional inherited activation requires proof';proof='Current source has a retained hook or object. Recorded country mentions alone do not prove an impossible branch. Validate the full guards and dynamic activation before selecting a repair.'
    records.append({'baseline_number':ordinal,'baseline_key':stable,'file':row['file'],'baseline_line':row['line'],'target':row['id'],'root':row['root_entry'],'current_same_line_target':same_line,'current_caller_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'status':status,'proof':proof,'previous_class':row['class'],'entry_chains':row['literal_entry_chains']})
counts=dict(collections.Counter(r['status'] for r in records))
assert len(records)==379 and len({r['baseline_key'] for r in records})==379
(OUT/'event-379-dispositions.json').write_bytes(json.dumps({'baseline_calls':379,'classes':counts,'rows':records},indent=2).encode('utf-8'))
lines=['# Reconciliation of the original 379 event calls','', 'Every baseline call retains a stable key, original target, caller, root, source hash, current line check and disposition. Opening guard results apply to the inspected 990 state assignment. Future country activation, dynamic scopes and macros remain separate evidence. Missing-country observations do not authorize deleting inherited content. False idea allowed/visible gates do not establish that scripted grants are impossible.','', '| Disposition | Calls |','| --- | --- |']
lines += [f'| {name} | {count} |' for name,count in counts.items()]
lines += ['', '## Per-call evidence','', '| Key | Caller | Root | Target | Disposition and proof |','| --- | --- | --- | --- | --- |']
for r in records:
    lines.append(f"| {r['baseline_key']} | [{r['file']}](<{(ROOT/r['file']).as_posix()}:{r['baseline_line']}>) | {r['root']} | {r['target']} | {r['status']}. {r['proof'].replace('|','/')} |")
(OUT/'event-379-dispositions.md').write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
print(json.dumps({'classes':counts,'source_line_drift':sum(not r['current_same_line_target'] for r in records)},indent=2))
