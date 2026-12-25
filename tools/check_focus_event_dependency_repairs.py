"""Verify the scoped Ixtal and event dependency repairs through production files."""
from pathlib import Path
import json
import re
from validate_hoi4_mod import load_localization, matching_brace, nested_block, parse_focuses, strip_comments

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'documentation/completion-audit/dependency-targeted-checks.json'


def event_definition(path, event_id):
    text = strip_comments(path.read_text(encoding='utf-8-sig'))
    matches = []
    for match in re.finditer(r'(?m)^(country_event|news_event|unit_leader_event)\s*=\s*\{', text):
        opening = text.index('{', match.start())
        closing = matching_brace(text, opening)
        assert closing is not None, path
        body = text[opening + 1:closing]
        identifier = re.search(r'\bid\s*=\s*([\w.\-]+)', body)
        if identifier and identifier[1] == event_id:
            matches.append((match[1], body))
    assert len(matches) == 1, (path, event_id, len(matches))
    return matches[0]


def normalize(text):
    return re.sub(r'\s+', ' ', text).strip()


def verify_affordability(trigger, cost=35):
    """Require the documented engine trigger and an inclusive paid boundary."""
    guard = normalize(trigger)
    assert guard == f'NOT = {{ has_political_power < {cost} }}', guard


def main():
    shared = {focus.focus_id: focus for focus in parse_focuses(ROOT / 'common/national_focus/generic-shared_focus.txt')}
    ixtal = {focus.focus_id: focus for focus in parse_focuses(ROOT / 'common/national_focus/IXT_focus.txt')}
    original = shared['NAV_effort']
    replacement = ixtal['IXT_naval_air_effort']
    assert normalize(original.completion_reward) == normalize(replacement.completion_reward)
    assert replacement.relative_position_id == original.relative_position_id == 'aviation_effort_2'
    for field in ('icon', 'x', 'y', 'cost', 'available_if_capitulated'):
        field_pattern = rf'(?m)^\s*{field}\s*=\s*(\S+)'
        assert re.search(field_pattern, original.body)[1] == re.search(field_pattern, replacement.body)[1], field
    assert normalize(nested_block(original.body, 'allow_branch')) == 'NOT = { tag = IXT }'
    assert re.findall(r'prerequisite\s*=\s*\{\s*focus\s*=\s*(\w+)', replacement.body) == ['aviation_effort_2']
    assert re.findall(r'prerequisite\s*=\s*\{\s*focus\s*=\s*(\w+)', original.body) == ['aviation_effort_2', 'flexible_navy']
    local_keys, _ = load_localization(ROOT)
    assert {'IXT_naval_air_effort', 'IXT_naval_air_effort_desc'} <= set(local_keys)
    checks = [{'slice': 'Ixtal naval-air focus', 'result': 'PASS reward, cost, position, art, capitulation behavior, localization and isolated prerequisite'}]
    targets = [
        ('common/decisions/runeterra-operations_decisions.txt', 'country_event', 'runeterra-operations-events.1', 'events/runeterra-operations_events.txt'),
        ('common/decisions/runeterra-operations_decisions.txt', 'news_event', 'runeterra-adjacency_rules-events_news.1', 'events/runeterra-adjacency_rules_NewsEvents.txt'),
        ('common/decisions/runeterra-special_projects_decisions.txt', 'news_event', 'runeterra-adjacency_rules-events_news.2', 'events/runeterra-adjacency_rules_NewsEvents.txt'),
    ]
    for caller, kind, event_id, definition in targets:
        body = (ROOT / caller).read_text(encoding='utf-8-sig')
        assert len(re.findall(rf'{kind}\s*=\s*\{{\s*id\s*=\s*{re.escape(event_id)}\b', body)) == 1
        assert 'runeterra-generic-' not in body
        assert event_definition(ROOT / definition, event_id)[0] == kind
        checks.append({'slice': event_id, 'result': 'PASS unique caller and matching definition type'})
    assert event_definition(ROOT / 'events/Generic.txt', 'generic.18')[0] == 'unit_leader_event'
    on_actions = (ROOT / 'common/on_actions/00_on_actions.txt').read_text(encoding='utf-8-sig')
    assert len(re.findall(r'unit_leader_event\s*=\s*\{\s*id\s*=\s*generic\.18\b', on_actions)) == 2
    checks.append({'slice': 'Wound notification', 'result': 'PASS definition matches both existing leader-scope callers'})
    shurima = {focus.focus_id: focus for focus in parse_focuses(ROOT / 'common/national_focus/shurima_focus.txt')}
    marai_events = ROOT / 'events/SHU_marai_dockyard_events.txt'
    idea_text = strip_comments((ROOT / 'common/ideas/SHU_marai_dockyard_ideas.txt').read_text(encoding='utf-8-sig'))
    for focus_id, event_id in [('SHU_marai_dockyards', 'SHU_marai_dockyards.1'), ('SHU_marai_dockyards_company', 'SHU_marai_dockyards.2')]:
        focus = shurima[focus_id]
        assert re.search(rf'country_event\s*=\s*\{{\s*id\s*=\s*{re.escape(event_id)}\s+days\s*=\s*5\s*\}}', focus.body)
        kind, body = event_definition(marai_events, event_id)
        assert kind == 'country_event'
        options = []
        for match in re.finditer(r'(?m)^    option\s*=\s*\{', body):
            opening = body.index('{', match.start())
            closing = matching_brace(body, opening)
            assert closing is not None
            options.append(body[opening + 1:closing])
        assert len(options) == 2
        paid, free = options
        assert f'name = {event_id}.a' in paid and f'name = {event_id}.b' in free
        verify_affordability(nested_block(paid, 'trigger'))
        assert re.search(r'add_political_power\s*=\s*-35\b', paid)
        assert re.findall(r'add_political_power\s*=\s*(-?\d+)\b', paid) == ['-35']
        assert nested_block(free, 'trigger') is None and 'add_political_power' not in free
        assert normalize(nested_block(paid, 'ai_chance')) == 'factor = 70'
        assert normalize(nested_block(free, 'ai_chance')) == 'factor = 30'
        if event_id.endswith('.1'):
            assert nested_block(paid, 'add_timed_idea') is None
            assert normalize(nested_block(free, 'add_timed_idea')) == 'idea = SHU_marai_dockyard_disruption days = 90'
            assert 'navy_experience' not in paid + free
        else:
            assert normalize(nested_block(paid, 'add_timed_idea')) == 'idea = SHU_marai_shipbuilding_partnership days = 180'
            assert nested_block(free, 'add_timed_idea') is None
            assert re.search(r'navy_experience\s*=\s*15\b', free)
        for key in re.findall(r'(?m)^\s*(?:title|desc|name)\s*=\s*(SHU_marai_dockyards\.[\w.]+)', body):
            assert key in local_keys, key
    for idea_id, expected in [('SHU_marai_dockyard_disruption', '-0.10'), ('SHU_marai_shipbuilding_partnership', '0.10')]:
        idea = nested_block(idea_text, idea_id)
        assert idea is not None
        assert normalize(nested_block(idea, 'modifier')) == f'industrial_capacity_dockyard = {expected}'
        assert idea_id in local_keys and idea_id + '_desc' in local_keys
    checks.append({'slice': 'Marai choices', 'result': 'PASS both five-day callers, exact PP gates/costs, free alternatives, national output modifiers, durations, naval XP, AI and English keys'})
    REPORT.write_bytes(json.dumps(checks, indent=2).encode('utf-8'))
    print('PASS Ixtal isolation, three shared event links, wound callers and all four Marai choices')


if __name__ == '__main__':
    main()
