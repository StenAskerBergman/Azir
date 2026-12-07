"""Prepare a disposable startup check using the actual compiled economy callbacks."""
import argparse
from pathlib import Path
import json

from build_owb_economy import HOST, ROOT, build
from owb_economy_runtime import assignments


def block(text, key):
    entry = next(item for item in assignments(text) if item.key == key)
    return entry.value[1:-1]


def smoke():
    outputs = build()
    script = outputs["common/scripted_guis/azir_owb_economy_trade_ledger_gui.txt"].decode("utf-8-sig")
    ledger = block(block(script, "scripted_gui"), "trade_ledger_window")
    enabled = block(block(ledger, "triggers"), "item_cost_click_enabled")
    purchase = block(block(ledger, "effects"), "item_cost_click")
    catalogue = json.loads((ROOT / "documentation/OWB Economy Research Aliases.json").read_text("utf-8"))
    model = catalogue["equipments"]["infantry_equipment_1"]["target"]
    archetype = catalogue["equipments"]["infantry_equipment"]["target"]
    event = f'''add_namespace = owb_economy_smoke
country_event = {{
    id = owb_economy_smoke.1
    hidden = yes
    is_triggered_only = yes
    immediate = {{
        log = "OWB ECONOMY SMOKE begin"
        if = {{
            limit = {{
                has_global_flag = caps_enabled_global_flag
                has_country_flag = caps_country_initalized_complete
                check_variable = {{ global.nodes_states^num = 24 }}
                check_variable = {{ country_organizations^num = 5 }}
            }}
            log = "OWB ECONOMY initialization PASS; nodes [?global.nodes_states^num|0], markets [?country_organizations^num|0], balance [?caps_number_display], net [?caps_net]."
            set_variable = {{ selected_market_organization = 1 }}
            set_temp_variable = {{ i = 0 }}
            set_temp_variable = {{ v = global.organization_market_arary_1^0 }}
            set_temp_variable = {{ caps_to_add = 1000 }}
            add_caps = yes
            set_variable = {{ owb_smoke_money_before = caps_number_display }}
            set_variable = {{ owb_smoke_vendor_before = global.gun_runner_inventory }}
            set_variable = {{ owb_smoke_stockpile_initially_empty = 0 }}
            if = {{
                limit = {{ NOT = {{ has_equipment = {{ {model} > 0 }} }} }}
                set_variable = {{ owb_smoke_stockpile_initially_empty = 1 }}
            }}
            if = {{
                limit = {{ {enabled} }}
                set_variable = {{ owb_smoke_money_expected = owb_smoke_money_before }}
                set_variable = {{ owb_smoke_vendor_expected = owb_smoke_vendor_before }}
                add_to_variable = {{ owb_smoke_vendor_expected = -250 }}
                set_temp_variable = {{ org_selector = selected_market_organization }}
                if = {{
                    limit = {{ calculate_deal_percentage = yes }}
                    set_temp_variable = {{ price_delta = global.organization_market_arary_1^0 }}
                    multiply_temp_variable = {{ price_delta = -1 }}
                    multiply_temp_variable = {{ price_delta = temp_org_discount }}
                    add_to_variable = {{ owb_smoke_money_expected = price_delta }}
                }}
                # GUI click callbacks receive a fresh dynamic-row context.
                set_temp_variable = {{ i = 0 }}
                set_temp_variable = {{ v = global.organization_market_arary_1^0 }}
                # Disposable control for a producer without a model variant.
                log = "OWB ECONOMY purchase row i=[?i|0] resolves [GetMarketEquipment][GetMarketEquipment2]; dynamic model [?num_equipment@{model}], archetype [?num_equipment@{archetype}], initially empty model stockpile [?owb_smoke_stockpile_initially_empty|0]."
                {purchase}
                set_variable = {{ owb_smoke_stockpile_result = -1 }}
                if = {{
                    limit = {{ NOT = {{ has_equipment = {{ {model} > 0 }} }} }}
                    set_variable = {{ owb_smoke_stockpile_result = 0 }}
                }}
                else_if = {{
                    limit = {{
                        has_equipment = {{ {model} > 249 }}
                        NOT = {{ has_equipment = {{ {model} > 250 }} }}
                    }}
                    set_variable = {{ owb_smoke_stockpile_result = 250 }}
                }}
                if = {{
                    limit = {{
                        check_variable = {{ owb_smoke_money_expected < owb_smoke_money_before }}
                        check_variable = {{ caps_number_display = owb_smoke_money_expected }}
                        check_variable = {{ global.gun_runner_inventory = owb_smoke_vendor_expected }}
                        check_variable = {{ owb_smoke_stockpile_initially_empty = 1 }}
                        check_variable = {{ owb_smoke_stockpile_result = 250 }}
                    }}
                    log = "OWB ECONOMY market purchase PASS; balance [?owb_smoke_money_before] -> [?caps_number_display], vendor stock [?owb_smoke_vendor_before] -> [?global.gun_runner_inventory], model stockpile 0 -> 250."
                }}
                else = {{ log = "OWB ECONOMY market purchase FAIL; balance [?caps_number_display] expected [?owb_smoke_money_expected], vendor stock [?global.gun_runner_inventory] expected [?owb_smoke_vendor_expected], model stockpile result [?owb_smoke_stockpile_result|0] expected 250 (-1 means other count). " }}
                log = "OWB ECONOMY after purchase dynamic model [?num_equipment@{model}], archetype [?num_equipment@{archetype}]."
            }}
            else = {{ log = "OWB ECONOMY market eligibility FAIL." }}
            set_variable = {{ owb_smoke_period_before = caps_number_display }}
            set_variable = {{ owb_smoke_period_net = caps_net }}
            set_variable = {{ owb_smoke_period_expected = owb_smoke_period_before }}
            add_to_variable = {{ owb_smoke_period_expected = owb_smoke_period_net }}
            clamp_variable = {{ var = owb_smoke_period_expected min = -1000 max = 25000 }}
            set_temp_variable = {{ caps_to_add = owb_smoke_period_net }}
            add_caps = yes
            if = {{
                limit = {{
                    NOT = {{ check_variable = {{ owb_smoke_period_net = 0 }} }}
                    check_variable = {{ caps_number_display = owb_smoke_period_expected }}
                }}
                log = "OWB ECONOMY isolated period payment PASS; [?owb_smoke_period_before] -> [?caps_number_display], net [?owb_smoke_period_net]."
            }}
            else = {{ log = "OWB ECONOMY isolated period payment FAIL; [?owb_smoke_period_before] -> [?caps_number_display], expected [?owb_smoke_period_expected], net [?owb_smoke_period_net]." }}
            if = {{
                limit = {{ NOT = {{ has_dynamic_modifier = {{ modifier = caps_bankruptcy_modifier }} }} }}
                set_variable = {{ caps_number_display = -100 }}
                set_variable = {{ caps_net = -10 }}
                check_bankrupt = yes
                if = {{
                    limit = {{ has_dynamic_modifier = {{ modifier = caps_bankruptcy_modifier }} }}
                    log = "OWB ECONOMY bankruptcy PASS."
                }}
                else = {{ log = "OWB ECONOMY bankruptcy FAIL: modifier was not applied." }}
            }}
            else = {{ log = "OWB ECONOMY bankruptcy FAIL: modifier was already present." }}
        }}
        else = {{ log = "OWB ECONOMY initialization FAIL; nodes [?global.nodes_states^num|0], markets [?country_organizations^num|0]." }}
        log = "OWB ECONOMY SMOKE COMPLETE"
    }}
    option = {{ name = OK }}
}}
'''
    return {
        "events/owb_economy_smoke.txt": event.encode("utf-8"),
        "common/on_actions/zzzz_owb_economy_smoke.txt": b'on_actions = { on_startup = { effect = { PLT = { country_event = owb_economy_smoke.1 } } } }\n',
        "descriptor.mod": b'name="Azir - OWB Economy Smoke"\nversion="1"\ndependencies={ "Azir - OWB Economy Preview" }\nsupported_version="1.20.*"\n',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--register-preview", action="store_true")
    args = parser.parse_args()
    if args.output.resolve() in {ROOT.resolve(), HOST.resolve()}:
        raise ValueError("Build the disposable smoke outside the live checkouts")
    outputs = smoke()
    for relative, data in outputs.items():
        path = args.output / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    if args.register_preview:
        descriptor = outputs["descriptor.mod"].decode() + f'path="{args.output.resolve().as_posix()}"\n'
        (HOST.parent / "azir_owb_economy_smoke.mod").write_text(descriptor, encoding="utf-8")
    print("Prepared native initialization, actual purchase callback, payment and bankruptcy smoke.")


if __name__ == "__main__":
    main()
