from pathlib import Path
from check_nox_baseline import decision,block
s=Path('common/decisions/NOX_granth_plot.txt').read_text(encoding='utf-8-sig')
t=Path('common/scripted_triggers/NOX_granth_plot.txt').read_text(encoding='utf-8-sig')
for k,valid in [('NOX_granth_suspend','NOX_granth_notice_choice_valid'),('NOX_granth_trust_command','NOX_granth_notice_choice_valid'),('NOX_granth_send_swain','NOX_granth_confrontation_choice_valid'),('NOX_granth_recall_officers','NOX_granth_confrontation_choice_valid')]:
 d=decision(s,k); a=block(d,r'available\s*=\s*\{'); c=block(d,r'complete_effect\s*=\s*\{')
 assert valid+' = yes' in a and valid+' = yes' in c and 'fire_only_once = no' in d
for flag in ('NOX_granth_notice_open','NOX_granth_confrontation_open'):
 assert 'flag = '+flag+' days < 21' in t
suspend=block(decision(s,'NOX_granth_suspend'),r'complete_effect\s*=\s*\{')
assert 'else = { add_political_power = 20 }' in suspend
swain=block(decision(s,'NOX_granth_send_swain'),r'complete_effect\s*=\s*\{')
for x in ('has_country_flag = NOX_granth_serving','NOT = { has_country_flag = NOX_granth_unavailable }','NOT = { command_power < 20 }','has_character = swainn','set_country_flag = NOX_granth_dead'): assert x in swain
recall=block(decision(s,'NOX_granth_recall_officers'),r'complete_effect\s*=\s*\{')
assert recall.index('NOX_granth_confrontation_choice_valid = yes') < recall.index('NOX_granth_close_disputed = yes') < recall.index('country_event = { id = nox_granth.5 }')
print('Granth action race guards pass; native timing untested.')
