"""Static contracts for the Icathian split, shared war and creature reinforcement."""
from collections import Counter
from pathlib import Path
import re

from check_champion_formation_links import direct_blocks
from validate_hoi4_mod import strip_comments

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    text = strip_comments((ROOT / path).read_text(encoding="utf-8-sig"))
    assert text.count("{") == text.count("}"), path
    return text


def block(text, name):
    return dict(direct_blocks(text))[name]


def check_biomass():
    units = {}
    for file in ("VOI_voidlings", "azir_voi_roster_battalions", "azir_voi_herald_siege",
                 "azir_voi_xersai_assault", "azir_voi_xersai_burrowers", "azir_voi_rupture_wardens"):
        units.update(direct_blocks(block(read(f"common/units/{file}.txt"), "sub_units")))
    costs = {"voidling": 100, "belveth_battalion": 65, "remora_battalion": 45,
             "kogmaw_battalion": 45, "chogath_battalion": 70, "herald_siege": 65, "xersai_assault": 45}
    for name, body in units.items():
        needs = block(body, "need").split()
        people = int(re.search(r"\bmanpower\s*=\s*(\d+)", body)[1])
        supply = float(re.search(r"\bsupply_consumption\s*=\s*([\d.]+)", body)[1])
        cost = costs.get(name.removeprefix("azir_voi_"))
        if cost:
            assert people == supply == 0 and needs == ["VOI_biomass", "=", str(cost)], name
            assert block(body, "essential").strip() == "VOI_biomass", name
        else:
            assert people > 0 and supply > 0 and "VOI_biomass" not in needs, name
    assert all("azir_voi_" + name in units for name in costs)
    equipment = block(read("common/units/equipment/VOI_biomass.txt"), "equipments")
    model = block(equipment, "VOI_biomass_1")
    assert "archetype = VOI_biomass" in model and "is_buildable = no" in model
    assert "always = no" in block(model, "can_be_lend_leased")
    tech = read("common/technologies/VOI_brood_growth.txt")
    assert "VOI_biomass_1" in block(block(block(tech, "technologies"), "azir_voi_brood_growth"), "enable_equipments")
    pulses = block(read("common/on_actions/VOI_biomass.txt"), "on_actions")
    host = block(read("common/scripted_triggers/VOI_biomass.txt"), "VOI_feeds_broods")
    for term in ("has_country_flag = embraced_the_void", "NOT = { has_country_flag = resisted_the_void }",
                 "has_tech = azir_voi_brood_growth", "has_capitulated = no"):
        assert term in host, term
    weekly = block(pulses, "on_weekly")
    for term in ("controls_state = 91", "controls_province = 2883", "VOI_feeds_broods = yes",
                 "VOI_biomass < 2000", "type = VOI_biomass_1", "amount = 100", "producer = ROOT"):
        assert term in weekly, term
    assert "controller =" not in weekly
    for pulse in ("on_daily", "on_capitulation"):
        hook = block(pulses, pulse)
        assert "VOI_feeds_broods = yes" in hook and "VOI_feed_from_war = yes" in hook
    war = block(read("common/scripted_effects/VOI_biomass.txt"), "VOI_feed_from_war")
    assert "controls_province" not in war and "has_equipment" not in war
    combat = block(war, "every_enemy_country")
    for term in ("clear_variable = VOI_paid_losses_k", "VOI_next_k = VOI_paid_losses_k",
                 "NOT = { casualties_inflicted_by = { opponent = PREV thousands < VOI_next_k } }",
                 "set_variable = { VOI_paid_losses_k = VOI_next_k }", "VOI_batches < 100",
                 "add_to_temp_variable = { VOI_next_k = 1 }", "VOI_war_biomass = 50"):
        assert term in combat, term
    assert "VOI_record_conquest = yes" in block(war, "every_controlled_state")
    assert war.count("add_equipment_to_stockpile") == 1 and "amount = VOI_war_biomass" in war
    assert "add_manpower" not in war
    monthly = block(pulses, "on_monthly")
    assert "VOI_feeds_broods = yes" in monthly and "has_war" not in monthly
    assert "VOI_consume_conquests = yes" in monthly and pulses.count("VOI_consume_conquests") == 1
    for hook in ("on_capitulation", "on_civil_war_end_before_annexation"):
        assert "every_owned_state = { VOI_record_conquest = yes }" in block(pulses, hook)
    effects = read("common/scripted_effects/VOI_biomass.txt")
    quota = block(effects, "VOI_record_conquest")
    assert "NOT = { has_variable = VOI_monthly_consumption }" in quota
    assert "VOI_monthly_consumption = state_population_k" in quota
    assert "multiply_variable = { VOI_monthly_consumption = 80 }" in quota
    harvest = block(effects, "VOI_consume_conquests")
    state = block(harvest, "every_controlled_state")
    for term in ("NOT = { has_state_flag = VOI_population_depleted }", "set_state_flag = VOI_population_depleted",
                 "owner = { has_war_with = ROOT }", "has_full_control_of_state = PREV", "is_owned_by = ROOT",
                 "has_variable = VOI_monthly_consumption", "VOI_debit = VOI_monthly_consumption",
                 "max = state_population", "multiply_temp_variable = { VOI_debit = -1 }",
                 "subtract_from_temp_variable = { VOI_consumed = state_population }",
                 "subtract_from_temp_variable = { VOI_consumed = state_population_k }",
                 "modulo_variable = { var = VOI_unconverted value = 250 }",
                 "divide_temp_variable = { VOI_consumed = 250 }"):
        assert term in state, term
    assert state.count("add_manpower = VOI_debit") == effects.count("add_manpower") == 1
    assert "amount = VOI_monthly_biomass" in harvest
    # Arithmetic model only. One contested month, then annexation with quota preserved.
    for initial in (1, 9, 10, 19, 100, 249, 250, 251, 499, 500, 1892172, 4519221):
        remaining, carry, paid = initial, 0, 0
        debit = max(1, (initial * 8 + 50) // 100)
        for month in range(1, 16):
            if month == 4:
                continue
            consumed = min(debit, remaining)
            remaining -= consumed
            income, carry = divmod(consumed + carry, 250)
            paid += income
            assert paid * 250 + carry + remaining == initial
            if initial == 1892172 and month == 13:
                assert remaining == 75684
        assert remaining == 0 and paid == initial // 250
        if initial == 1892172:
            assert (paid, carry) == (7568, 172)
    for name in ("VOI_biomass_and_resistance", "VOI_civil_war"):
        loc = read(f"localisation/english/{name}_l_english.yml")
        assert "8%" in loc and "Every 250 people consumed yield one biomass" in loc
    troops = read("common/scripted_effects/VOI_civil_war.txt")
    assert "type = VOI_biomass_1 amount = 500" in block(troops, "VOI_raise_rupture_host")
    assert "VOI_biomass" not in block(troops, "VOI_raise_resistance")
    assert Counter(re.findall(r'division_template = \\"([^\\]+)\\"', troops)) == {
        "Resistance Division": 7, "Rupture Brood": 4, "Rupture Cultists": 3}
    assert 'name = "Rupture Cultists"' in troops
    host = block(troops, "VOI_raise_rupture_host")
    cultists = next(b for k, b in direct_blocks(host) if k == "if" and 'name = "Rupture Cultists"' in b)
    assert block(block(cultists, "division_template"), "regiments").count("infantry = {") == 3


def check_fracture():
    triggers = read("common/scripted_triggers/VOI_resistance_fracture.txt")
    pressure = block(block(triggers, "VOI_home_front_broken"), "count_triggers")
    homes = [int(x) for x in re.findall(r"NOT = \{ controls_state = (\d+) \}", pressure)]
    assert sorted(homes) == [92, 93, 95, 98] and "amount = 2" in pressure
    seat = block(triggers, "VOI_rival_seat")
    assert "is_capital = no" in seat and "has_full_control_of_state = PREV" in seat
    assert "NOT = { has_country_flag = VOI_resistance_fractured }" in block(triggers, "VOI_can_fracture")
    warning = read("common/decisions/VOI_resistance_fracture.txt")
    mission = block(block(warning, "VOI_resistance_command"), "VOI_hold_the_coalition")
    for key in ("activation", "visible", "timeout_effect"):
        assert "VOI_can_fracture = yes" in block(mission, key)
    assert "cancel_if_not_visible = yes" in warning and "days_mission_timeout = 14" in warning
    split = read("common/scripted_effects/VOI_resistance_fracture.txt")
    join = block(block(block(split, "VOI_form_rival_government"), "if"), "create_dynamic_country")
    assert "targeted_alliance = ROOT enemy = event_target:VOI_common_enemy" in block(join, "add_to_war")
    assert "declare_war_on" not in split and "start_civil_war" not in split
    assert split.index("has_war_with = event_target:VOI_common_enemy") < split.index("transfer_units_fraction")
    assert "army_ratio = 0.30" in split and "stockpile_ratio = 0.30" in split
    events = read("events/VOI_resistance_fracture.txt")
    ids = {int(re.search(r"id = icathia\.(\d+)", b)[1]): b for k, b in direct_blocks(events) if k == "country_event"}
    assert sorted(ids) == list(range(10, 17))
    assert "VOI_rival_survives = yes" in ids[12] and "id = icathia.7" in ids[12]
    assert "id = icathia.14 days = 180" in ids[13]
    for term in ("VOI_rival_survives = yes", "NOT = { has_stability < 0.55 }",
                 "VOI_revive_the_grand_wizard_council", "annex_country", "declare_war_on"):
        assert term in ids[14], term
    assert "start_civil_war" not in ids[14]
    loc = read("localisation/english/VOI_biomass_and_resistance_l_english.yml")
    for key in re.findall(r"(?:title|desc|name) = (icathia\.\d+\.\w+)", events):
        assert f'{key}: "' in loc, key


def check_hunger():
    triggers = read("common/scripted_triggers/VOI_hunger.txt")
    effects = read("common/scripted_effects/VOI_hunger.txt")
    hooks = block(read("common/on_actions/VOI_hunger.txt"), "on_actions")
    actions = read("common/decisions/VOI_hunger.txt")
    category = read("common/decisions/categories/VOI_hunger.txt")
    events = read("events/VOI_hunger.txt")
    loc = read("localisation/english/VOI_hunger_l_english.yml")
    keys = re.findall(r'^\s*([\w.]+): "', loc, re.M)
    assert len(set(keys)) == len(keys)
    ids = [b for k, b in direct_blocks(events) if k == "country_event"]
    by_id = {int(re.search(r"id = voi_hunger\.(\d+)", b)[1]): b for b in ids}
    assert len(ids) == len(by_id) == 10
    calls = re.findall(r"country_event = \{ id = voi_hunger\.(\d+)", effects + actions + events)
    assert set(map(int, calls)) == set(by_id)
    for k in re.findall(r"(?:title|desc|name|custom_effect_tooltip) = ([\w.]+)", events + actions):
        assert k in keys, k
    for k in ("VOI_hunger_conference", "VOI_offer_ceasefire"):
        assert k in keys and k + "_desc" in keys
    assert "VOI_hunger_active = yes" in category
    weekly = block(block(read("common/on_actions/VOI_biomass.txt"), "on_actions"), "on_weekly")
    assert "VOI_resistance_still_fighting = yes" in weekly
    gate = block(triggers, "VOI_resistance_still_fighting")
    assert "NOT = { has_country_flag = VOI_rupture_exhausted }" in gate
    for term in ("resisted_the_void", "VOI_primary_civil_war_side", "VOI_rival_government", "has_capitulated = no"):
        assert term in block(gate, "any_enemy_country")
    assert "VOI_hunger_progress = yes" in block(hooks, "on_daily")
    for hook in ("on_capitulation", "on_annex", "on_civil_war_end_before_annexation"):
        assert "VOI_end_hunger = yes" in block(hooks, hook)
    progress = block(effects, "VOI_hunger_progress")
    assert "save_global_event_target_as = VOI_hunger_host" in progress
    assert "VOI_resistance_still_fighting = no" in progress
    assert "set_country_flag = VOI_rupture_exhausted" in progress
    assert "clr_global_flag = VOI_hunger_ceasefires" in block(effects, "VOI_end_hunger")
    assert set(re.findall(r"controls_state = (\d+)", progress)) == {"92", "93", "95", "98"}
    assert progress.count("has_state_flag = VOI_population_depleted") == 4
    group = block(read("common/scripted_triggers/SHU_scripted_triggers.txt"), "is_shurima")
    offer = block(block(actions, "VOI_hunger_conference"), "VOI_offer_ceasefire")
    assert set(block(offer, "targets").split()) == set(re.findall(r"original_tag = (\w+)", group))
    assert "white_peace" not in offer and "VOI_hunger_offer@ROOT" in offer
    bilateral = block(triggers, "VOI_hunger_bilateral")
    for country in ("ROOT", "FROM"):
        assert f"has_war_with = {country}" in bilateral
        assert f"has_war_together_with = {country}" in bilateral
    assert events.count("white_peace") == events.count("set_truce") == 1
    accept, decline = [b for k, b in direct_blocks(by_id[7]) if k == "option"]
    assert "VOI_hunger_bilateral = yes" in block(accept, "hidden_effect")
    assert accept.index("white_peace = FROM") < accept.index("NOT = { has_war_with = FROM }") < accept.index("set_truce = { target = FROM days = 180 }")
    assert "white_peace" not in decline and "set_truce" not in decline
    join, refuse = [b for k, b in direct_blocks(by_id[5]) if k == "option"]
    assert "has_defensive_war_with = event_target:VOI_hunger_host" in triggers
    assert "VOI_hunger_can_defend = yes" in block(join, "hidden_effect")
    assert "single_target_only = yes" in join and "add_to_war" not in refuse
    assert events.count("add_to_war") == 1 and "declare_war_on" not in events


def check_expansion():
    triggers = read("common/scripted_triggers/VOI_expansion.txt")
    effects = read("common/scripted_effects/VOI_expansion.txt")
    hooks = block(read("common/on_actions/VOI_expansion.txt"), "on_actions")
    event = block(read("events/VOI_expansion.txt"), "country_event")
    strategy = block(read("common/ai_strategy/VOI_expansion.txt"), "VOI_population_front")
    for term in ("is_ai = yes", "VOI_rupture_exhausted", "VOI_feeds_broods = yes",
                 "tag = event_target:VOI_hunger_host"):
        assert term in block(triggers, "VOI_ai_host"), term
    for term in ("VOI_ai_host = yes", "has_war = no", "has_civil_war = no", "is_subject = no",
                 "num_divisions > 5", "days > 59"):
        assert term in block(triggers, "VOI_ai_can_expand"), term
    for term in ("is_neighbor_of = ROOT", "can_declare_war_on = PREV", "has_truce_with = PREV",
                 "has_non_aggression_pact_with = PREV", "is_in_faction_with = PREV",
                 "num_divisions > VOI_opponent_limit"):
        assert term in block(triggers, "VOI_ai_valid_neighbour"), term
    assert "VOI_opponent_limit = 1.5" in effects
    assert "has_state_flag = VOI_population_depleted" in block(triggers, "VOI_ai_living_border")
    assert "is_owned_and_controlled_by = ROOT" in block(triggers, "VOI_ai_peace_target")
    weekly = block(hooks, "on_weekly")
    assert "VOI_ai_host = yes" in weekly and "VOI_ai_can_expand = yes" in weekly
    assert "clr_country_flag = VOI_ai_preparing" in block(hooks, "on_war")
    plan = block(effects, "VOI_ai_plan_invasion")
    front = block(effects, "VOI_ai_prioritise_front")
    for scan in (plan, front):
        assert "state_population_k > VOI_best_population" in scan
        assert "VOI_best_population = state_population_k" in scan
    assert "every_neighbor_country" in plan and "every_owned_state" in plan
    assert "id = voi_expansion.1 days = 30" in plan
    assert "type = prepare_for_war id = PREV value = 100" in plan
    assert "type = prepare_for_war id = PREV value = -100" in event
    for term in ("VOI_ai_valid_neighbour = yes", "VOI_ai_peace_target = yes"):
        assert term in plan and term in event
    for term in ("has_country_flag = VOI_ai_preparing", "VOI_ai_can_expand = yes",
                 "is_owned_by = event_target:VOI_ai_opponent"):
        assert event.index(term) < event.index("declare_war_on")
    assert event.count("declare_war_on") == 1 and "target = event_target:VOI_ai_opponent" in event
    assert "every_enemy_country" in front and "owner = { has_war_with = ROOT }" in front
    assert "flag = VOI_ai_feeding_front days = 7" in front
    assert "VOI_ai_host = yes" in block(strategy, "enable")
    assert "abort_when_not_enabled = yes" in strategy and "type = front_unit_request" in strategy
    assert "has_state_flag = VOI_ai_feeding_front" in strategy
    # Map-derived opening and post-127 frontiers. Use actual history populations.
    populations = {}
    for state in (125, 126, 127, 128, 312):
        history = "\n".join(read(path) for path in (ROOT / "history/states").glob(f"{state}-*.txt"))
        populations[state] = int(re.search(r"\bmanpower\s*=\s*(\d+)", history)[1])
    def choose(border, excluded=()):
        return max((i for i in border if i not in excluded), key=populations.get, default=None)
    opening = [312, 127, 128]
    assert choose(opening) == 127
    assert choose(opening, [127]) == 128
    assert choose(opening, opening) is None
    assert choose([125, 126, 128, 312]) == 126


def check_brood_recruitment():
    triggers = read("common/scripted_triggers/VOI_brood_recruitment.txt")
    effects = read("common/scripted_effects/VOI_brood_recruitment.txt")
    hooks = block(read("common/on_actions/VOI_brood_recruitment.txt"), "on_actions")
    event = block(read("events/VOI_brood_recruitment.txt"), "country_event")
    focus = block(read("common/national_focus/void_focus.txt"), "focus_tree")
    for name in ("VOI_Void_Prophet", "VOI_Voidborn_Soldiers"):
        item = next(b for k, b in direct_blocks(focus) if k == "focus" and f"id = {name}\n" in b)
        assert "factor = 100" in block(item, "ai_will_do")
    assert 'name = "Voidling Brood"' in item and item.count("azir_voi_voidling = {") == 10
    unit = block(block(read("common/units/VOI_voidlings.txt"), "sub_units"), "azir_voi_voidling")
    assert "training_time = 90" in unit and "VOI_biomass = 100" in unit
    for term in ("is_ai = yes", "VOI_feeds_broods = yes", "has_country_flag = VOI_primary_civil_war_side",
                 "has_completed_focus = VOI_Voidborn_Soldiers", 'has_template = "Voidling Brood"'):
        assert term in block(triggers, "VOI_ai_brood_command"), term
    assert "is_owned_and_controlled_by = ROOT" in block(triggers, "VOI_ai_brood_site")
    assert "VOI_ai_plan_brood = yes" in block(hooks, "on_weekly")
    assert "is_locked = no" in block(hooks, "on_daily")
    budget = block(effects, "VOI_ai_brood_budget")
    for term in ("num_target_equipment_in_armies@VOI_biomass", "num_equipment_in_armies@VOI_biomass",
                 "min = 0", "has_war = yes", "VOI_brood_threshold = 300", "VOI_brood_threshold = 999"):
        assert term in budget, term
    plan = block(effects, "VOI_ai_plan_brood")
    assert "is_locked = yes" in plan and "add_equipment_to_stockpile" not in plan
    assert "VOI_brood_threshold = VOI_biomass_promised" in plan
    assert "add_to_variable = { VOI_biomass_promised = 1000 }" in plan
    assert "id = voi_broods.1 days = 90" in plan and "id = voi_broods.1" in event
    for step in (plan, event):
        assert "VOI_ai_brood_site = yes" in step and "VOI_ai_brood_budget = yes" in step
        assert "has_equipment = { VOI_biomass > VOI_brood_threshold }" in step
    assert event.index("subtract_from_variable = { VOI_biomass_promised = 1000 }") < event.index("VOI_ai_brood_command = yes") < event.index("VOI_ai_deploy_brood = yes")
    deploy = block(effects, "VOI_ai_deploy_brood")
    assert deploy.index("amount = -1000") < deploy.index("check_variable = { VOI_brood_spent = 1000 }") < deploy.index("create_unit")
    assert deploy.count("num_equipment@VOI_biomass") == 2 and "amount = VOI_brood_spent" in deploy
    assert deploy.count("create_unit") == 1 and r'division_template = \"Voidling Brood\"' in deploy
    assert "add_manpower" not in effects

    # Budget simulation. Only the oldest ready order can take its payment.
    def simulate(stock, days, war=False, losses=None, takeover=None):
        due, births = [], []
        for day in range(days + 1):
            gap = (losses or {}).get(day, 0)
            ai = takeover is None or day < takeover
            available = stock - gap - (300 if war else 0)
            if day in due:
                due.remove(day)
                if ai and available >= 1000:
                    stock -= 1000
                    available -= 1000
                    births.append(day)
            if ai and day % 7 == 0 and available >= (1 + len(due)) * 1000:
                due.append(day + 90)
            assert stock >= 0
        return stock, births, due
    assert simulate(999, 180) == (999, [], [])
    assert simulate(1000, 89) == (1000, [], [90])
    assert simulate(1000, 90) == (0, [90], [])
    assert simulate(2299, 97, True) == (1299, [90], [])
    assert simulate(2300, 97, True) == (300, [90, 97], [])
    assert simulate(1500, 90, True, {90: 201}) == (1500, [], [])
    assert simulate(1500, 90, True, {90: 200}) == (500, [90], [])
    assert simulate(1000, 90, takeover=60) == (1000, [], [])
    stock, births, due = simulate(25919, 365, True)
    assert (stock, len(births), due) == (919, 25, [])


if __name__ == "__main__":
    check_biomass()
    check_fracture()
    check_hunger()
    check_expansion()
    check_brood_recruitment()
    print("PASS: AI brood recruitment, Void AI expansion, The Hunger Beyond Icathia, weekly, combat and occupation biomass, human logistics, Resistance split and postwar settlement (source only).")
