from pathlib import Path
from check_nox_baseline import focus,block
s=Path('common/national_focus/NOX_noxus_focus.txt').read_text(encoding='utf-8-sig')
w=focus(s,'NOX_whispers_in_foreign_courts')
for text in ('has_dlc = "La Resistance"','add_ideas = NOX_whispers_abroad','add_political_power = 35','bonus = 0.25 uses = 1 category = support_logistics_tech_category','NOX_ms_guile_5_tt'): assert text in w
tech=Path('common/technologies/owb_support_research.txt').read_text(encoding='utf-8-sig')
assert 'support_logistics_tech_category' in tech
f=focus(s,'NOX_focus_on_guile')
for text in ('has_intelligence_agency = no','create_intelligence_agency = yes','NOX_trifarix_gain_guile_10 = yes','set_country_flag = NOX_trifarix_ms_intelligence_agency','NOT = { has_country_flag = NOX_guile_focus_receipt }','set_country_flag = NOX_guile_focus_receipt','limit = { has_country_flag = NOX_trifarix_ms_intelligence_agency } NOX_trifarix_gain_guile_10 = yes'): assert text in f
m=Path('common/scripted_effects/NOX_trifarix_effects.txt').read_text(encoding='utf-8-sig')
assert 'NOT = { has_country_flag = NOX_trifarix_ms_intelligence_agency } has_intelligence_agency = yes' in m
loc=Path('localisation/english/focus_NOX_noxus_l_english.yml').read_text(encoding='utf-8-sig')
assert 'logistics companies and mobile logistics' in loc
print('Noxus intelligence fallback and milestone source checks pass; DLC and timing untested.')
