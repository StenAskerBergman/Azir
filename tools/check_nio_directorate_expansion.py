"""Source checks for the prepared NIO directorate branch; not an engine test."""
from pathlib import Path
from check_nox_baseline import focus

fragment = Path('common/national_focus/NIO_politics.txt').read_text(encoding='utf-8')
ideas = Path('common/ideas/NIO_directorate_expansion.txt').read_text(encoding='utf-8')
for key, parent in [('NIO_officer_roster','NIO_separate_the_payroll'), ('NIO_reserve_drills','NIO_officer_roster'), ('NIO_supply_discipline','NIO_reserve_drills'), ('NIO_shore_exercises','NIO_officer_roster')]:
    node = focus(fragment, key)
    assert 'prerequisite = { focus = '+parent+' }' in node
    assert 'cost = 5' in node
assert 'has_idea = NIO_officers_directorate' in focus(fragment,'NIO_officer_roster')
assert 'has_idea = NIO_officers_directorate_2' in focus(fragment,'NIO_supply_discipline')
assert 'idea = NIO_shore_exercises_idea days = 180' in focus(fragment,'NIO_shore_exercises')
for key in ('NIO_officers_directorate_2','NIO_officers_directorate_3','NIO_shore_exercises_idea'):
    assert key in ideas
print('NIO directorate integrated source checks pass; native behavior untested.')
