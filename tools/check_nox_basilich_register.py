from pathlib import Path
from check_nox_baseline import decision


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


witness = decision(read("common/decisions/NOX_first_witness.txt"), "NOX_witness_soldier")
assert "set_country_flag = NOX_witness_soldier_casualty_record" in witness
register = decision(read("common/decisions/NOX_basilich_casualty_register.txt"), "NOX_file_basilich_casualty_register")
for term in ("has_country_flag = NOX_witness_soldier_casualty_record", "has_country_flag = NOX_witness_soldier_discount", "NOT = { has_country_flag = NOX_basilich_casualty_register_filed }", "202 = { is_owned_and_controlled_by = ROOT }", "has_capitulated = no", "capital_scope = { is_controlled_by = ROOT }"):
    assert register.count(term) == 2
assert "set_country_flag = NOX_basilich_casualty_register_filed" in register
for forbidden in ("add_manpower", "add_stability", "transfer_state", "set_nationality"):
    assert forbidden not in register
print("Basilich casualty register source checks pass; availability and timing require native verification.")
