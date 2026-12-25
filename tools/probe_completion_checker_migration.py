"""Reject representative regressions through the real checkers, in memory only."""
import contextlib
import io
import json
from pathlib import Path
from unittest.mock import patch

import check_ionia_united_defense as ionia
import check_focus_event_dependency_repairs as dependency

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'documentation/completion-audit/checker-migration'


def main():
    text_read = Path.read_text
    cases = []

    def reject(checker, label, relative, before, after):
        target = (ROOT / relative).resolve()
        original = text_read(target, encoding='utf-8-sig')
        assert before in original, ('stale mutation fixture', label)
        mutated = original.replace(before, after, 1)

        def read(path, *args, **kwargs):
            return mutated if path.resolve() == target else text_read(path, *args, **kwargs)

        with patch.object(Path, 'read_text', read), patch.object(Path, 'write_bytes', return_value=0):
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    checker()
                except (AssertionError, KeyError, ValueError) as error:
                    cases.append({'probe': label, 'source': relative, 'result': 'PASS rejected',
                                  'exception': type(error).__name__, 'diagnostic': str(error)})
                else:
                    raise AssertionError(('checker accepted corruption', label))

    # Positive controls run through the same entry points before any mutation.
    for checker in (ionia.main, dependency.main):
        with contextlib.redirect_stdout(io.StringIO()), patch.object(Path, 'write_bytes', return_value=0):
            checker()
    fx = 'common/scripted_effects/ION_united_front.txt'
    rules = 'common/scripted_triggers/ION_united_front.txt'
    actions = 'common/on_actions/ION_united_front.txt'
    events = 'events/ION_united_front.txt'
    for args in (
        ('wrong war callback', actions, 'on_declare_war = {', 'on_war_relation_added = {'),
        ('missing invader marker', actions, 'set_country_flag = nvf_target@FROM', 'set_country_flag = wrong_marker'),
        ('civil-war invitation allowed', rules, 'has_civil_war = no', 'has_civil_war = yes'),
        ('missing helper definition', rules, 'nvf_invading_ROOT = {', 'missing_invader_ROOT = {'),
        ('shortened reply window', fx, 'flag = nvf_window_ION days = 14', 'flag = nvf_window_ION days = 13'),
        ('shortened invitation cooldown', fx, 'flag = nvf_recent@ROOT days = 18', 'flag = nvf_recent@ROOT days = 1'),
        ('decline enters war', events, 'nvf_answer_ION = yes', 'nvf_fight_ION = yes'),
        ('aid fails to record answer', fx, 'nvf_send_aid_ION = {\n\tnvf_answer_ION = yes', 'nvf_send_aid_ION = {\n\tnvf_explain_aid = yes'),
        ('penalty before successful war entry', fx, 'limit = { has_war_with = event_target:nvf_enemy }', 'limit = { always = yes }'),
        ('wrong faction war target', fx, 'targeted_alliance = ION', 'targeted_alliance = BHL'),
        ('wrong reply event', fx, 'id = nvfront.1', 'id = nvfront.99'),
        ('duplicate helper definition', rules, 'nvf_open = {', 'nvf_open = { always = yes }\nnvf_open = {'),
        ('missing English response key', 'localisation/english/ION_united_front_l_english.yml', 'nvfront.title:0', 'missing_title:0'),
    ):
        reject(ionia.main, *args)

    marai = 'events/SHU_marai_dockyard_events.txt'
    for args in (
        ('old invalid PP trigger', marai, 'has_political_power < 35', 'political_power < 35'),
        ('exclusive paid boundary', marai, 'NOT = { has_political_power < 35 }', 'has_political_power > 35'),
        ('wrong paid boundary', marai, 'has_political_power < 35', 'has_political_power < 36'),
        ('wrong paid charge', marai, 'add_political_power = -35', 'add_political_power = -34'),
        ('extra paid charge', marai, 'add_political_power = -35', 'add_political_power = -35\n        add_political_power = -1'),
        ('free alternative gated', marai, 'name = SHU_marai_dockyards.1.b', 'name = SHU_marai_dockyards.1.b\n        trigger = { has_political_power > 35 }'),
        ('wrong disruption duration', marai, 'days = 90', 'days = 89'),
        ('wrong partnership duration', marai, 'days = 180', 'days = 179'),
        ('wrong free navy XP', marai, 'navy_experience = 15', 'navy_experience = 14'),
        ('wrong national dockyard output', 'common/ideas/SHU_marai_dockyard_ideas.txt', 'industrial_capacity_dockyard = -0.10', 'industrial_capacity_dockyard = -0.20'),
        ('wrong event dispatch type', 'common/decisions/runeterra-operations_decisions.txt', 'country_event = { id = runeterra-operations-events.1', 'news_event = { id = runeterra-operations-events.1'),
        ('wrong wound event type', 'events/Generic.txt', 'unit_leader_event = {\n\tid = generic.18', 'country_event = {\n\tid = generic.18'),
    ):
        reject(dependency.main, *args)
    OUT.mkdir(exist_ok=True)
    (OUT / 'ionia-dependency-probes.json').write_text(json.dumps(cases, indent=2) + '\n', encoding='utf-8')
    print(f'PASS {len(cases)} in-memory Ionian and dependency corruptions rejected; positive controls pass')


if __name__ == '__main__':
    main()
