"""Prepare an explicitly invoked disposable coring check for the OWB preview."""
from owb_coring_identity import country_registration, state_registration


def build_coring_test_scenario(outputs):
    outputs["events/owb_coring_test.txt"] = b"""add_namespace = owb_coring_test

country_event = {
    id = owb_coring_test.1
    hidden = yes
    is_triggered_only = yes
    immediate = {
        if = {
            limit = { NOT = { has_country_flag = owb_coring_test_prepared } }
            random_owned_state = {
                limit = {
                    is_controlled_by = ROOT
                    is_core_of = ROOT
                    is_capital = no
                    any_neighbor_state = { is_owned_and_controlled_by = ROOT is_core_of = ROOT }
                }
                remove_core_of = ROOT
                set_compliance = 100
                set_resistance = 0
                set_state_flag = owb_coring_test_target
                ROOT = {
                    set_country_flag = owb_coring_test_prepared
                    set_technology = { tribal_tech_access_tech = 1 tribal_tech_visibility_tech = 1 }
                    add_political_power = 1000
                }
                log = "OWB coring test prepared state [This.GetName] ([?id]). Disposable save only."
            }
        }
        if = {
            limit = { NOT = { has_country_flag = owb_coring_test_prepared } }
            log = "OWB coring test found no controlled non-capital core bordering another owned core."
        }
    }
}

country_event = {
    id = owb_coring_test.2
    hidden = yes
    is_triggered_only = yes
    immediate = {
        every_owned_state = {
            limit = { has_state_flag = owb_coring_test_target }
            if = {
                limit = { coring_political_power_cost_trigger = yes }
                log = "OWB coring test [This.GetName] ([?id]): PP cost [?coring_var_coring_cost], country factor [?ROOT.coring_cost_country_factor], effective factor [?coring_cost_factor]."
            }
        }
    }
}

country_event = {
    id = owb_coring_test.3
    hidden = yes
    is_triggered_only = yes
    immediate = {
        if = {
            limit = { has_country_flag = owb_coring_test_prepared }
            set_country_flag = reduced_texas_coring_cost
            every_owned_state = {
                limit = { has_state_flag = owb_coring_test_target }
                if = {
                    limit = { coring_political_power_cost_trigger = yes }
                    log = "OWB coring geography before registration: state [?id], factor [?coring_cost_factor]."
                }
                __SOURCE_STATE_REGISTRATION__
                if = {
                    limit = { coring_political_power_cost_trigger = yes }
                    log = "OWB coring geography after source state 429 registration: state [?id], factor [?coring_cost_factor]."
                }
            }
        }
    }
}

country_event = {
    id = owb_coring_test.4
    hidden = yes
    is_triggered_only = yes
    immediate = {
        if = {
            limit = { has_country_flag = owb_coring_test_prepared }
            __SOURCE_COUNTRY_REGISTRATION__
            if = {
                limit = { has_country_flag = owb_coring_source_tag_ARM }
                event_target:owb_coring_source_country_ARM = {
                    log = "OWB coring ARM identity explicitly resolves to [This.GetName]."
                }
            }
            else = {
                log = "OWB coring ARM identity registration rejected an existing binding."
            }
        }
    }
}
"""
    path = "events/owb_coring_test.txt"
    outputs[path] = outputs[path].replace(
        b"__SOURCE_STATE_REGISTRATION__", state_registration(429).encode())
    outputs[path] = outputs[path].replace(
        b"__SOURCE_COUNTRY_REGISTRATION__", country_registration("ARM").encode())
    # Console-forced hidden events can still display a window. Supply a harmless
    # option so the test cannot leave an empty, undismissable popup.
    outputs[path] = outputs[path].replace(b"[?id]", b"[This.GetID]").replace(
        b"\n}\n", b"\n    option = { name = OK }\n}\n")
