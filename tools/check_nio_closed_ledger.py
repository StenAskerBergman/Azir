from pathlib import Path
from check_nox_baseline import focus
s=Path('common/national_focus/NIO_politics.txt').read_text(encoding='utf-8-sig')
for key in ('NIO_patron_accounts','NIO_quiet_procurement','NIO_private_instructors','NIO_merchant_debts','NIO_open_redactions','NIO_new_auditors','NIO_public_contracts'):
 f=focus(s,key)
 assert 'cost = 5' in f and 'completion_reward' in f
for key in ('NIO_patron_accounts','NIO_quiet_procurement','NIO_private_instructors','NIO_merchant_debts'):
 f=focus(s,key)
 assert 'NOT = { has_completed_focus = NIO_limit_the_countersignature }' in f and 'cancel_if_invalid = yes' in f
opening=focus(s,'NIO_limit_the_countersignature')
for idea in ('NIO_sealed_appointments','NIO_sealed_appointments_2','NIO_closed_ledger'):
 assert 'remove_ideas = '+idea in opening
assert 'NIO_household_registration_recorded' not in focus(s,'NIO_new_auditors')
print('NIO closed-ledger source checks pass; cross-country admissibility and native timing untested.')
