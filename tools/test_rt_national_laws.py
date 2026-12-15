"""Evaluate the subset of HOI4 conditions used in Azir's national law gates, without launching HOI4."""
import re
import unittest
from validate_rt_policies import ROOT, blocks, nested_block, script

TRIGGERS = dict(blocks(script("common/scripted_triggers/rt_national_law_triggers.txt")
                       + "\n" + script("common/scripted_triggers/rt_policy_triggers.txt")))
LAWS = {}
SLOTS = {}
for path in (ROOT / "common/ideas").glob("rt_*.txt"):
    if not path.name.startswith(("rt_policy_", "rt_national_laws_")):
        continue
    for slot, group in blocks(nested_block(script(path), "ideas")):
        for name, body in blocks(group):
            LAWS[name] = body
            SLOTS[name] = slot


def evaluate(body, facts, mode="AND"):
    tokens = iter(re.findall(r"\w+|[{}=]", body))

    def group(op):
        values = []
        for key in tokens:
            if key == "}":
                break
            assert next(tokens) == "="
            value = next(tokens)
            if value == "{":
                values.append(group(key))
            elif key in TRIGGERS:
                values.append(evaluate(TRIGGERS[key], facts) == (value == "yes"))
            elif key == "always":
                values.append(value == "yes")
            elif key == "tooltip":
                continue
            else:
                assert key in ("original_tag", "is_subject_of", "has_country_flag", "has_idea",
                               "has_government", "has_war", "has_completed_focus"), key
                values.append((key, value) in facts)
        return {"AND": all(values), "custom_trigger_tooltip": all(values), "OR": any(values),
                "NOT": not any(values), "NOR": not any(values)}[op]

    return group(mode)


def eligible(tag, *, flags=(), ideas=(), focuses=(), overlord="", govt="", war=False, visible=False):
    facts = {("original_tag", tag), ("is_subject_of", overlord), ("has_government", govt),
             ("has_war", "yes" if war else "no")}
    for verb, items in (("has_country_flag", flags), ("has_idea", ideas), ("has_completed_focus", focuses)):
        facts.update((verb, item) for item in items)
    fields = ("allowed", "visible") if visible else ("allowed", "visible", "available")
    return {name.removeprefix("rt_nlaw_") for name, body in LAWS.items()
            if name.startswith("rt_nlaw_") and all(evaluate(nested_block(body, f), facts) for f in fields)}


class NationalLaws(unittest.TestCase):
    def test_icathia(self):
        for tag, base in (("VOI", []), ("D01", ["VOI_primary_civil_war_side"])):
            self.assertFalse(eligible(tag, flags=base))
            resist = base + ["resisted_the_void"]
            self.assertEqual(eligible(tag, flags=resist), {"hybrid_accord", "purist_vow"})
            self.assertEqual(eligible(tag, flags=resist, ideas=["rt_nlaw_hybrid_accord"]),
                             {"hybrid_accord", "hybrid_guides", "hybrid_witness"})
            self.assertEqual(eligible(tag, flags=resist, ideas=["rt_nlaw_purist_vow"]),
                             {"purist_vow", "purist_lamp", "purist_archive"})
            self.assertEqual(eligible(tag, flags=base + ["embraced_the_void"]), {"void_chorus"})
            self.assertFalse(eligible(tag, flags=resist + ["embraced_the_void"]))
        self.assertFalse(eligible("ION", flags=["resisted_the_void"]))

    def test_xer(self):
        self.assertEqual(eligible("XER", govt="mages"), {"order_conclave"})
        self.assertEqual(eligible("XER", govt="chiefdom", ideas=["rt_nlaw_order_conclave"]),
                         {"enclave_standards"})
        for ideas, flags, expected in [(["Lawless_slavery"], [], False), ([], [], False),
                                       ([], ["XER_slavery_abolished"], True)]:
            laws = eligible("XER", govt="mages", ideas=ideas + ["rt_nlaw_order_conclave"], flags=flags)
            self.assertEqual("order_petitions" in laws, expected)

    def test_subjects(self):
        for tag, ruler, first in [("NIO", "NOX", "nio_rolls"), ("BLZ", "NOX", "coast_customs"),
                                  ("TRS", "NOX", "coast_customs"), ("UZR", "NOX", "coast_customs"),
                                  ("ZAU", "PLT", "zau_dispensary"), ("CRY", "PLT", "cry_claim"),
                                  ("MUD", "PLT", "mud_charter")]:
            ideas = ["MUD_medarda_charter"] if tag == "MUD" else []
            self.assertEqual(eligible(tag, overlord=ruler, ideas=ideas), {first})
            self.assertEqual(len(eligible(tag, overlord=ruler, ideas=ideas, visible=True)), 3)
            for other in ("", "IXT", "PLT" if ruler == "NOX" else "NOX"):
                self.assertFalse(eligible(tag, overlord=other, ideas=ideas + ["rt_nlaw_" + first], visible=True))
        self.assertFalse(eligible("MUD", overlord="PLT"))
        self.assertFalse(eligible("PLT"))
        self.assertFalse(eligible("NOX"))

    def test_thralls(self):
        self.assertEqual(eligible("AVA", war=True), {"ava_hearth"})
        self.assertEqual(eligible("AUR"), {"aur_tide"})
        self.assertEqual(eligible("MRE"), {"mre_asylum"})
        for tag in ("FRO", "WIN", "URS"):
            self.assertNotIn("hearth_captives", eligible(tag))
            self.assertTrue({"hearth_kin", "hearth_season", "hearth_captives"} <= eligible(tag, war=True))
            self.assertNotIn("thralls_custody", eligible(tag))
        for focus, active in (("reinforce_the_true_ice", "thralls_watch"), ("harvest_the_true_ice", "thralls_haul")):
            laws = eligible("FRO", focuses=["FRO_the_price_of_the_seal", "FRO_" + focus],
                            ideas=["rt_nlaw_hearth_kin", "rt_nlaw_thralls_custody"])
            self.assertEqual({name for name in laws if name.startswith("thralls_")}, {"thralls_custody", active})
        self.assertNotEqual(SLOTS["rt_nlaw_thralls_custody"], SLOTS["rt_nlaw_hearth_captives"])

    def test_repeal_and_fallbacks(self):
        for name, body in LAWS.items():
            if not name.startswith("rt_nlaw_"):
                continue
            for parent in re.findall(r"has_idea = (rt_nlaw_\w+)", nested_block(body, "available")):
                self.assertNotEqual(SLOTS[parent], SLOTS[name])
                guard = nested_block(LAWS[parent], "allowed_to_remove")
                self.assertFalse(evaluate(guard, {("has_idea", name)}))
                self.assertTrue(evaluate(guard, set()))
        cleanup = script("common/scripted_effects/rt_national_law_effects.txt")
        hooks = script("common/on_actions/rt_national_laws.txt")
        for effect, _ in blocks(cleanup):
            self.assertIn(effect + " = yes", hooks)
        swaps = re.findall(r"remove_idea = (\w+) add_idea = (\w+)", cleanup)
        self.assertEqual(len(set(swaps)), 30)
        for old, new in swaps:
            self.assertEqual(SLOTS[old], SLOTS[new])
            self.assertIn("default = yes", LAWS[new])


if __name__ == "__main__":
    unittest.main()
