from pathlib import Path

registry = Path('localisation/english/NIO_registry_talks_l_english.yml').read_text(encoding='utf-8-sig')
frontier = Path('localisation/english/ION_frontier_settlement_l_english.yml').read_text(encoding='utf-8-sig')
keys = ('NIO_registry_offer_68_desc', 'NIO_registry_offer_70_desc', 'NIO_registry_offer_both_desc', 'NIO_registry_confirm_last_68_desc', 'NIO_registry_confirm_last_70_desc', 'NIO_registry_confirm_last_both_desc', 'NIO_legacy_confirm_faelor_desc')
for key in keys:
    line = next(line for line in registry.splitlines() if line.strip().startswith(key + ':'))
    assert '[?NIO.num_researched_technologies|0]' in line
    assert 'claims' in line and 'equipment' in line
line = next(line for line in frontier.splitlines() if line.strip().startswith('NIO_coast_propose_faelor_desc:'))
assert '[?NIO.num_researched_technologies|0]' in line and 'claims' in line
print('NIO transfer disclosure source checks pass; counts and incomplete lists require native verification.')
