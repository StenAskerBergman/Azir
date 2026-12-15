"""Compare the twenty OWB equipment rewards and walk every regular research route."""
from itertools import product
from ledger import Path, blocks, txt, re, t, e, rows, units, value

baseline = Path('diagnostics/owb-990-baseline/build/stage/common')
original = blocks(txt(baseline/'technologies/owb_tech_robotics.txt'))
equipment = {}
for path in (baseline/'units/equipment').glob('owb_arm_*robot_eq.txt'):
    equipment.update(blocks(txt(path).lstrip()))

def fields(body):
    # Resource names were converted to Runeterra equivalents during the OWB import.
    body = re.sub(r'resources\s*=\s*\{[^}]*\}', '', re.sub('#.*', '', body))
    return dict(re.findall(r'(?m)^\s*(\w+)\s*=\s*([^\s{}]+)', body))

def profile(source, key):
    model = fields(source[key])
    stats = fields(source[model['archetype']]) | model
    ignore = {'visual_level', 'parent', 'priority', 'picture', 'year'}
    return {k:v for k,v in stats.items() if k not in ignore}

def members(block, key):
    match = re.search(r'\b' + key + r'\s*=\s*\{([^{}]*)\}', block)
    return match[1].split() if match else []

assert original.keys() == t.keys()
rewards = {tech:members(body,'enable_equipments') for tech,body in original.items()
           if 'enable_equipments' in body}
assert len(rewards) == 20
profiles = set()
for tech, models in rewards.items():
    assert members(t[tech],'enable_equipments') == models
    key, = models
    actual = profile(e,key)
    assert profile(equipment,key) == actual, key
    profiles.add(tuple(sorted((k,v) for k,v in actual.items()
                              if k not in ('archetype','build_cost_ic'))))
assert len(profiles) == 20
watch = 'robot_securitron_cnp_tech'
assert members(t[watch],'enable_equipments') == ['rt_victorious_blitzcrank_equipment']
assert members(t[watch],'security_robot') == members(original[watch],'security_robot') != []
assert len(members(t['robot_securitron_tech_1'],'sub_technologies')) == 3
print('20 original rewards and distinct stat profiles preserved, extra Victorious retains Watch bonuses')

regular = {k for k,v in t.items() if 'robotics_tech_level_' in v}
edges = {k:set(re.findall(r'leads_to_tech\s*=\s*(\w+)',t[k])) for k in regular}
pairs = {k:members(t[k],'xor')[0] for k in regular if members(t[k],'xor')}
assert len(pairs) == 8 and all(pairs[v] == k for k,v in pairs.items())
branches = [(k,v) for k,v in pairs.items() if k < v]
root = 'robot_makeshift_automatons_tech'
assert regular - set.union(*edges.values()) == {root}
for excluded in product(*branches):
    reached = set()
    queue = [root]
    while queue:
        node = queue.pop()
        if node in reached or node in excluded:
            continue
        reached.add(node)
        queue.extend(edges[node])
    assert reached == regular - set(excluded), excluded

for tech, label, model, unit, *_ in rows:
    assert value(e[model],'archetype') in members(units[unit],'need'), label
    if tech not in regular:
        assert members(t[tech],'enable_subunits') == [unit], label
        assert 'has_country_flag = rt_unique_' in t[tech] and 'dependencies =' not in t[tech]
    if 'load_oob' in t[tech]:
        template = 'unlock_' + unit
        assert f'load_oob = "{template}"' in t[tech]
        assert re.search(r'\b'+unit+r'\s*=',txt(Path('history/units')/(template+'.txt')))
print('16 routes each reach 24 compatible projects. Independent Unique units and template links verified.')
