from pathlib import Path
from check_nox_baseline import decision,read,block
s=read('common/decisions/NOX_delverhold_terms.txt')
o=decision(s,'NOX_del_offer_terms')
for t in ('has_completed_focus = NOX_the_ironspike_tithes','NOX_del_offer_start_valid = yes','NOX_del_reply_window days = 21','NOX_del_terms_pending'): assert t in o,t
assert o.count('NOX_del_offer_start_valid = yes') >= 2
t=read('common/scripted_triggers/NOX_delverhold_terms.txt')
for x in ('is_controlled_by = NOX','is_controlled_by = DEL','is_owned_and_controlled_by = DEL','NOT = { has_war_with = DEL }','has_capitulated = no'): assert x in t,x
offer_guard=block(t,r'^NOX_del_offer_start_valid\s*=\s*\{')
for x in ('NOX_del_terms_pending','NOX_del_inspection_offer','NOX_del_inspection_active','NOX_del_domestic_account_pending','NOX_del_ore_pact','NOX_del_relief_period','NOX_del_terms_cooldown','NOX_del_terms_participants_valid = yes'): assert x in offer_guard,x
inspection_guard=block(t,r'^NOX_del_inspection_start_valid\s*=\s*\{')
for x in ('has_country_flag = NOX_del_inspection_offer','has_country_flag = NOX_del_inspection_window','NOX_del_account_examined','NOX_del_inspection_active','NOX_del_terms_participants_valid = yes'): assert x in inspection_guard,x
domestic_guard=block(t,r'^NOX_del_domestic_account_start_valid\s*=\s*\{')
for x in ('NOX_del_terms_failed','NOX_del_terms_pending','NOX_del_inspection_offer','NOX_del_inspection_active','NOX_del_domestic_account_pending','NOX_del_domestic_account_examined','has_capitulated = no','capital_scope = { is_controlled_by = NOX }'): assert x in domestic_guard,x
domestic=decision(s,'NOX_del_domestic_accounts')
assert domestic.count('NOX_del_domestic_account_start_valid = yes') >= 2
assert 'else = { add_political_power = 15 }' in domestic
assert 'NOT = { has_country_flag = NOX_del_domestic_account_examined } has_capitulated = no' in domestic
ship=decision(s,'DEL_del_terms_shipments'); relief=decision(s,'DEL_del_terms_relief'); refuse=decision(s,'DEL_del_terms_refuse'); offer=decision(s,'DEL_del_terms_inspection'); inspect=decision(s,'NOX_del_begin_inspection')
for x in ('NOT = { has_political_power < 20 }','add_political_power = -20','add_political_power = 20','NOX_del_ore_pact days = 365','DEL_del_ore_agreement days = 365','clr_country_flag = NOX_del_terms_failed'): assert x in ship,x
assert 'NOX_del_civilian_agreement' in relief and 'clr_country_flag = NOX_del_terms_failed' in relief
assert 'NOX_del_terms_fail = yes' in refuse
assert 'NOX_del_inspection_offer' in offer and 'NOX_del_inspection_window days = 21' in offer
for x in ('cost = 10','days_remove = 35','NOX_del_inspection_cancel = yes','NOX_del_account_examined','category = industry_specialisation_category','category = extraction_category','NOX_del_reply_window days = 21','NOX_witness_steward_discount','NOT = { has_political_power < 30 }','NOT = { has_political_power < 20 }','add_political_power = -20','NOX_del_inspection_discount_used'): assert x in inspect,x
assert inspect.count('NOX_del_inspection_start_valid = yes') >= 2
assert 'else = { add_political_power = 10 }' in inspect
for x in (ship,relief,refuse,offer):
 assert x.count('has_country_flag = NOX_del_terms_pending') >= 3 and x.count('has_country_flag = NOX_del_reply_window') >= 3
for x in (ship,relief,refuse,offer,inspect): assert 'transfer_state' not in x and 'set_owner' not in x
tech=read('common/technologies/owb_tech_industry.txt')
assert 'industry_specialisation_category' in tech and 'extraction_category' in tech
for file in ('events/NOX_delverhold_terms.txt','common/decisions/NOX_delverhold_terms.txt','common/on_actions/NOX_delverhold_terms.txt','common/scripted_effects/NOX_delverhold_terms.txt','common/scripted_triggers/NOX_delverhold_terms.txt'):
 depth=0
 for ch in read(file):
  if ch=='{': depth+=1
  elif ch=='}': depth-=1
  assert depth>=0,file
 assert depth==0,file
h=read('common/on_actions/NOX_delverhold_terms.txt')
assert 'FROM.FROM = { state = 178 }' in h and 'set_country_flag = NOX_del_inspection_interrupted' in h
assert 'has_country_flag = NOX_del_inspection_interrupted' in s
for x in ('NOX_del_reply_window','NOX_del_terms_fail = yes','NOX_del_terms_participants_valid = yes','remove_ideas = NOX_del_ore_pact_idea','clr_country_flag = DEL_del_ore_agreement','NOX_del_inspection_window'): assert x in h,x
assert 'limit = { NOT = { NOX_del_terms_participants_valid = yes } } set_country_flag = { flag = NOX_del_terms_cooldown days = 90 }' in h
cancel=block(read('common/scripted_effects/NOX_delverhold_terms.txt'),r'^NOX_del_inspection_cancel\s*=\s*\{')
for x in ('NOX_del_inspection_active','NOX_del_inspection_discount_used','add_political_power = 10','add_political_power = 30','set_country_flag = NOX_witness_steward_discount'): assert x in cancel,x
print('Delverhold initial terms and inspection source guards pass; native timing untested.')
