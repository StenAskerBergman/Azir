"""Check focus prerequisite alternatives and exclusions as propositional clauses."""
from pathlib import Path
import json
OUT = Path.cwd() / 'documentation/completion-audit'
evidence = json.loads((OUT / 'whole-graph.json').read_text(encoding='utf-8'))
graph = evidence['focus_graph']

def satisfiable(clauses):
    """Use unit propagation and branch on a shortest unsatisfied clause."""
    while True:
        if any(not clause for clause in clauses):
            return False
        units = {clause[0] for clause in clauses if len(clause) == 1}
        if any(-literal in units for literal in units):
            return False
        if not units:
            break
        clauses = [tuple(literal for literal in clause if -literal not in units)
                   for clause in clauses if not units.intersection(clause)]
    if not clauses:
        return True
    literal = min(clauses, key=len)[0]
    return satisfiable(clauses + [(literal,)]) or satisfiable(clauses + [(-literal,)])

results = []
for tree in evidence['trees']:
    included = set(tree['included'])
    variables = {name: index + 1 for index, name in enumerate(sorted(included))}
    clauses = []
    for name in sorted(included):
        identifier = variables[name]
        if name not in graph:
            clauses.append((-identifier,))
            continue
        for group in graph[name]['groups']:
            if group:
                clauses.append(tuple([-identifier] + [variables[parent] for parent in group if parent in variables]))
        for excluded in graph[name]['exclusions']:
            if excluded in variables:
                clauses.append((-identifier, -variables[excluded]))
    blocked = [name for name in sorted(included)
               if not satisfiable(clauses + [(variables[name],)])]
    results.append({'tree': tree['id'], 'nodes_checked': len(included),
                    'clauses': len(clauses), 'structurally_unsatisfiable': blocked})

summary = {'trees': len(results), 'node_tree_cases': sum(row['nodes_checked'] for row in results),
           'unsatisfiable_cases': sum(len(row['structurally_unsatisfiable']) for row in results)}
(OUT / 'route-satisfiability.json').write_bytes(json.dumps({'summary': summary, 'trees': results}, indent=2).encode('utf-8'))
lines = ['# Prerequisite and exclusion satisfiability', '',
         'Every node in each expanded tree is checked against cumulative prerequisite groups, alternatives within each group and mutual exclusions. External prerequisite nodes are unavailable in this structural model. Availability blocks, bypasses, civil-war inheritance and conditional joint membership remain outside the model. A failed structural case requires source review before a gameplay change.', '',
         '| Tree | Node cases | Clauses | Unsatisfiable targets |',
         '| --- | --- | --- | --- |']
lines.extend(f"| {row['tree']} | {row['nodes_checked']} | {row['clauses']} | {', '.join(row['structurally_unsatisfiable'])} |" for row in results)
(OUT / 'route-satisfiability.md').write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
print(summary)
