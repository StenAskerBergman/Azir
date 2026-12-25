"""Source and arithmetic checks for WIN raid equipment. No native game execution."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def blocks(folder):
    file = ROOT / "common" / folder / "WIN_raid_equipment.txt"
    text = re.sub(r"#.*", "", file.read_text(encoding="utf-8-sig"))
    assert "$" not in text and text.count("{") == text.count("}")
    return {name: " ".join(body.split()) for name, body in
            re.findall(r"^(\w+) = \{(.*?)^\}", text, re.M | re.S)}


def threshold(trigger):
    return int(re.search(r"has_equipment = \{ infantry_equipment > (\d+) \}", trigger)[1])


def check():
    triggers = blocks("scripted_triggers")
    effects = blocks("scripted_effects")
    kit = triggers["WIN_raid_has_kit"]
    loot = triggers["WIN_raid_has_loot"]
    reserve = effects["WIN_raid_commit_kit"]
    refund = effects["WIN_raid_return_kit"]
    assert threshold(kit) == 99 and threshold(loot) == 24
    assert "NOT = { has_country_flag = WIN_raid_kit_committed }" in kit
    assert "limit = { WIN_raid_has_kit = yes }" in reserve
    assert "set_country_flag = WIN_raid_kit_committed" in reserve
    assert "limit = { has_country_flag = WIN_raid_kit_committed }" in refund
    assert "clr_country_flag = WIN_raid_kit_committed" in refund
    debit, credit = (int(re.search(r"amount = (-?\d+)", s)[1]) for s in (reserve, refund))
    assert debit == -100 and credit == 100
    assert "type = infantry_equipment_1" in refund
    for stock in (0, 99, 100, 101, 1000):
        on_hand, committed = stock, False
        for action in ("return", "commit", "commit", "return", "return"):
            if action == "commit" and not committed and on_hand > threshold(kit):
                on_hand += debit
                committed = True
            elif action == "return" and committed:
                on_hand += credit
                committed = False
            assert on_hand >= 0 and on_hand + credit * committed == stock
        assert on_hand == stock

    transfer = effects["WIN_raid_transfer_loot"]
    assert "WIN_raid_has_loot = yes" in transfer and "NOT = { tag = WIN }" in transfer
    assert "add_equipment_to_stockpile" not in transfer and transfer.count("send_equipment") == 1
    sequence = [
        "set_variable = { WIN_raid_loot = 0 }",
        "set_temp_variable = { WIN_raid_before = num_equipment@infantry_equipment }",
        "set_temp_variable = { WIN_raid_amount = WIN_raid_before }",
        "clamp_temp_variable = { var = WIN_raid_amount min = 0 max = WIN_raid_cap }",
        "send_equipment = { target = WIN type = infantry_equipment amount = WIN_raid_amount }",
        "subtract_from_temp_variable = { WIN_raid_before = num_equipment@infantry_equipment }",
        "set_variable = { WIN.WIN_raid_loot = WIN_raid_before }",
    ]
    positions = [transfer.index(step) for step in sequence]
    assert positions == sorted(positions)
    for cap in (37, 75, 150, 300):
        helper = effects[f"WIN_raid_take_loot_{cap}"]
        assert helper == f"set_temp_variable = {{ WIN_raid_cap = {cap} }} WIN_raid_transfer_loot = yes"
        for stock in range(401):
            requested = min(stock, cap) if stock > threshold(loot) else 0
            for sent in (0, requested // 2, requested):
                remaining = stock - sent
                reported = stock - remaining
                assert 0 <= reported <= min(cap, stock)
                assert stock >= 25 or not reported
    print("PASS WIN raid stock thresholds, guarded reserve/refund, four caps and partial transfers (static)")


if __name__ == "__main__":
    check()
