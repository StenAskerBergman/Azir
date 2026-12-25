from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]


def block(text, pattern):
    match = re.search(pattern, text, re.M)
    assert match, pattern
    start = text.index('{', match.start())
    depth = 0
    for pos in range(start, len(text)):
        depth += (text[pos] == '{') - (text[pos] == '}')
        if depth == 0:
            return text[start:pos + 1]
    raise AssertionError('unbalanced block')


def main():
    tree = (root / 'common/national_focus/NOX_noxus_focus.txt').read_text(encoding='utf-8-sig')
    focus = block(tree, r'focus\s*=\s*\{\s*id\s*=\s*NOX_unleash_the_juggernaut\b')
    assert 'country_event = { id = nox_sion_vault.1 }' in focus
    assert 'add_timed_idea' not in focus and 'NOX_trifarix_gain_might_5 = yes' in focus
    event = (root / 'events/NOX_baseline_sion_vault.txt').read_text(encoding='utf-8-sig')
    shut = block(event, r'option\s*=\s*\{\s*name\s*=\s*nox_sion_vault\.1\.shut\b')
    authorized = block(event, r'option\s*=\s*\{\s*name\s*=\s*nox_sion_vault\.1\.authorize\b')
    assert 'add_stability = 0.03' in shut and 'NOX_undead_juggernaut' not in shut
    for part in ('has_war = yes', '190 = { is_owned_and_controlled_by = ROOT }',
                 'has_character = faris', 'has_character = dresslanger',
                 'NOT = { has_political_power < 35 }', 'add_political_power = -35',
                 'add_stability = -0.03', 'NOX_sion_commission_active',
                 'add_timed_idea = { idea = NOX_undead_juggernaut days = 365 }'):
        assert part in authorized, part
    cleanup = (root / 'common/on_actions/NOX_baseline_sion_vault.txt').read_text(encoding='utf-8-sig')
    for part in ('on_daily_NOX', 'has_country_flag = NOX_sion_commission_active',
                 'has_war = no', 'NOT = { 190 = { is_owned_and_controlled_by = ROOT } }',
                 'remove_ideas = NOX_undead_juggernaut'):
        assert part in cleanup, part
    loc = (root / 'localisation/english/NOX_baseline_sion_vault_l_english.yml').read_text(encoding='utf-8-sig')
    for key in ('nox_sion_vault.1.t', 'nox_sion_vault.1.d', 'nox_sion_vault.1.shut', 'nox_sion_vault.1.authorize'):
        assert re.search(r'^\s*' + re.escape(key) + r':\d', loc, re.M), key
    assert all(t.count('{') == t.count('}') for t in (event, cleanup))
    print('PASS: Sion vault choice, eligibility, costs and scoped cleanup (static)')


if __name__ == '__main__':
    main()
