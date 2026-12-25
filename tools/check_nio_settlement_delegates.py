from pathlib import Path
f=Path('common/national_focus/NIO_politics.txt').read_text(encoding='utf-8-sig')
i=Path('common/ideas/NIO_settlement_delegates.txt').read_text(encoding='utf-8-sig')
for key in ('household_census','requisition_receipts','schools_and_homes','open_forum'): assert 'id = NIO_'+key in f
assert 'NIO_guarantee_households' in f and 'NIO_municipal_council_2' in f and 'NIO_municipal_council_3' in f
assert 'stability_factor = 0.08' in i and 'stability_factor = 0.09' in i
assert 'political_power_factor = 0.03' in i
print('NIO settlement delegate integrated source checks pass; native behavior untested.')
