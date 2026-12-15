"""Exercise the actual law-selection conditions, without running the game."""
import re
import unittest

from test_rt_national_laws import LAWS, evaluate
from validate_rt_policies import blocks, nested_block, script


def settlement(*ideas, flags=()):
    facts = {("has_idea", i) for i in ideas} | {("has_country_flag", f) for f in flags}
    effect = nested_block(script("common/scripted_effects/rt_settlements.txt"), "rt_review_freedom")
    for kind, body in blocks(effect):
        if kind == "else" or evaluate(nested_block(body, "limit"), facts):
            return re.search(r"add_ideas = rt_freedom_(\w+)", body)[1]
    raise AssertionError("Missing fallback")


class Settlements(unittest.TestCase):
    def test_legislation(self):
        self.assertEqual(settlement(), "custom")
        for stage in ("lawless", "protected", "licensed", "rights", "service"):
            self.assertEqual(settlement("Lawless_slavery", "SHU_trade_" + stage), stage)
        for flag in ("XER_slavery_abolished", "SHU_emancipation_enforced", "SHU_lawless_slavery_outlawed"):
            self.assertEqual(settlement(flags=[flag]), "abolished")
        self.assertEqual(script("common/decisions/SHU_slavery_laws.txt").count("rt_review_freedom = yes"), 5)

    def test_frontier(self):
        self.assertEqual(settlement("SHU_slaver_state", "Lawless_slavery"), "state")
        self.assertEqual(settlement("SHK_slave_profiteers"), "pens")
        self.assertEqual(settlement("SHK_abhorrent_slave_empire"), "empire")

    def test_shrine_access(self):
        for name in ("rt_shrine_open", "rt_shrine_keepers", "rt_spiritual_walkers"):
            gate = nested_block(LAWS[name], "available")
            urs = {("original_tag", "URS")}
            self.assertTrue(evaluate(gate, urs))
            self.assertFalse(evaluate(gate, urs | {("has_country_flag", "URS_shrines_closed")}))
        self.assertFalse(evaluate(nested_block(LAWS["rt_spiritual_walkers"], "available"),
                                  {("original_tag", "SHU")}))

    def test_covenant(self):
        gate = nested_block(LAWS["rt_wild_magic_groves"], "available")
        self.assertTrue(evaluate(gate, {("original_tag", "ION")}))
        self.assertFalse(evaluate(gate, {("has_country_flag", "rt_grove_breached")}))
        self.assertFalse(evaluate(gate, {("original_tag", "DEM")}))
        for key in ("roads", "guards"):
            self.assertIn("add_ideas = rt_covenant_" + key, script("events/ION_constitution.txt"))


if __name__ == "__main__":
    unittest.main()
