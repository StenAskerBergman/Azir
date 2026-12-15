"""Static checks for Shurima's licence record and the families at the well."""
from itertools import product
import re
import unittest

from test_rt_national_laws import evaluate
from validate_rt_policies import ROOT, blocks, nested_block, script


DECISIONS = script("common/decisions/SHU_slavery_laws.txt")
EVENTS = script("events/rt_caravan_papers.txt")
ACTIVE, REVIEW, CROSSING = [body for key, body in blocks(EVENTS) if key == "country_event"]


def available(event, field, flags):
    facts = {("has_country_flag", "rt_caravan_" + flag) for flag in flags}
    for key, body in blocks(event):
        if key == field and evaluate(nested_block(body, "trigger") or "", facts):
            yield body


class CaravanTests(unittest.TestCase):
    def test_completion_and_repeal(self):
        self.assertIn("set_country_flag = rt_caravan_register_complete",
                      script("history/countries/SHU - Shurima.txt"))
        decisions = dict(blocks(nested_block(DECISIONS, "SHU_labor_law_category")))
        self.assertEqual(len(decisions), 5)
        for body in decisions.values():
            end = nested_block(body, "remove_effect")
            self.assertLess(end.rindex("add_ideas"), end.index("rt_review_freedom = yes"))
        enact = nested_block(decisions["SHU_pass_slaver_rights_act"], "remove_effect")
        repeal = nested_block(decisions["SHU_pass_slave_rights_act"], "remove_effect")
        mark = "set_country_flag = rt_caravan_ever_licensed"
        self.assertLess(enact.index(mark), enact.index("country_event = rt_caravan.1"))
        self.assertLess(repeal.index(mark), repeal.index("remove_ideas = SHU_slaver_licensing_law"))
        self.assertIn("id = rt_caravan.2 days = 10", repeal)
        self.assertIn("id = rt_caravan.3 days = 30", REVIEW)
        self.assertNotIn("clr_country_flag = rt_caravan_ever_licensed", DECISIONS + EVENTS)
        self.assertNotRegex(EVENTS, r"(?:add|remove|swap)_ideas\s*=")

    def test_records_and_local_answers(self):
        self.assertEqual(len(list(available(ACTIVE, "option", set()))), 2)
        for complete, licensed in product([True, False], repeat=2):
            flags = ({"register_complete"} if complete else set()) | ({"ever_licensed"} if licensed else set())
            expected = "former" if licensed else "forged" if complete else "unknown"
            desc, = available(REVIEW, "desc", flags)
            self.assertIn("rt_caravan.2." + expected, desc)
            options = list(available(REVIEW, "option", flags))
            self.assertEqual(len(options), 2 if licensed else 1)
            for option in options:
                answers = re.findall(r"set_country_flag = rt_caravan_(\w+)", option)
                response, = available(CROSSING, "desc", answers)
                choice, = available(CROSSING, "option", answers)
                if "rt_caravan.2.defend" in option:
                    self.assertIn(".refusal", response)
                    self.assertIn(".detour", choice)
                elif expected == "unknown":
                    self.assertIn(".inquiry", response)
                else:
                    self.assertIn(".hire", choice)

    def test_recovery(self):
        gate = nested_block(nested_block(DECISIONS, "rt_caravan_check_register"), "visible")
        for tag, settled, called in product(("SHU", "XER"), (True, False), (True, False)):
            facts = {("original_tag", tag)}
            if settled:
                facts.add(("has_country_flag", "SHU_emancipation_enforced"))
            if called:
                facts.add(("has_country_flag", "rt_caravan_review_called"))
            self.assertEqual(evaluate(gate, facts), tag == "SHU" and settled and not called)

    def test_text(self):
        loc = (ROOT / "localisation/english/rt_caravan_papers_l_english.yml").read_bytes()
        self.assertTrue(loc.startswith(b"\xef\xbb\xbf"))
        keys = re.findall(r'^ (\S+):0 ".+"$', loc.decode("utf-8-sig"), re.M)
        expected = re.findall(r"(?:title|desc|name|text|custom_effect_tooltip) = (rt_caravan\.\S+)", EVENTS)
        self.assertCountEqual(keys, expected + ["rt_caravan_check_register", "rt_caravan_check_register_desc"])


if __name__ == "__main__":
    unittest.main()
