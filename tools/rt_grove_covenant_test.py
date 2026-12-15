"""Static contract for the two Ionia covenant outcomes and their one-time road project."""
import re
import unittest

from validate_rt_policies import ROOT, blocks, nested_block, script


class GroveCovenant(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.category = script("common/decisions/categories/rt_grove_covenant.txt")
        cls.choices = dict(blocks(nested_block(script("common/decisions/rt_grove_covenant.txt"),
                                               "rt_grove_covenant")))
        cls.event = script("events/rt_grove_covenant.txt")
        cls.spirit = script("common/ideas/rt_grove_covenant.txt")

    def test_requirements_and_exclusivity(self):
        self.assertIn("has_country_flag = ION_constitution_vastayan", self.category)
        self.assertIn("has_completed_focus = ION_an_assembly_at_the_grove", self.category)
        self.assertIn("original_tag = ION", self.category)
        for key, outcome in [("reroute", "rerouted"), ("negotiate", "corridor"),
                             ("cross_boundary", "breached"), ("make_restitution", "restitution")]:
            choice = self.choices["rt_grove_" + key]
            conditions = nested_block(choice, "available")
            self.assertIn("ION_campaign_council_seated = yes", conditions)
            self.assertIn("77 = { is_owned_by = ION is_controlled_by = ION }", conditions)
            result = nested_block(choice, "complete_effect")
            self.assertIn("set_country_flag = rt_grove_" + outcome, result)
            self.assertNotRegex(result, "army_experience|add_building_construction|add_manpower")
            if outcome == "restitution":
                self.assertIn("has_country_flag = rt_grove_breached", nested_block(choice, "visible"))
                self.assertIn("clr_country_flag = rt_grove_breached", result)
            else:
                self.assertIn("NOT = { has_country_flag = rt_grove_project_settled }",
                              nested_block(choice, "visible"))
                self.assertIn("set_country_flag = rt_grove_project_settled", result)
                self.assertIn("idea = rt_grove_road_crews", result)
                if outcome != "breached":
                    self.assertNotIn("remove_ideas", result)

    def test_restore_exactly_the_withdrawn_cooperation(self):
        original = script("events/ION_constitution.txt")
        breach = nested_block(self.choices["rt_grove_cross_boundary"], "complete_effect")
        repair = nested_block(self.choices["rt_grove_make_restitution"], "complete_effect")
        self.assertIn("set_country_flag = rt_grove_ever_breached", breach)
        self.assertNotIn("clr_country_flag = rt_grove_ever_breached", repair)
        self.assertIn("set_country_flag = rt_grove_guides_withdrew", nested_block(breach, "if"))
        self.assertIn("has_country_flag = rt_grove_guides_withdrew", nested_block(repair, "if"))
        for branch, flag, idea in [("if", "treaty_roads", "guides"),
                                    ("else", "sanctuary_guards", "sanctuary_patrols")]:
            self.assertRegex(original, rf"set_country_flag = ION_vastayan_{flag}\s+add_ideas = ION_vastayan_{idea}")
            self.assertIn("remove_ideas = ION_vastayan_" + idea, nested_block(breach, branch))
            self.assertIn("add_ideas = ION_vastayan_" + idea, nested_block(repair, branch))
            for key, decision in self.choices.items():
                gate = nested_block(decision, "available")
                self.assertIn("has_country_flag = ION_vastayan_" + flag, gate)
                if key != "rt_grove_make_restitution":
                    self.assertIn("has_idea = ION_vastayan_" + idea, gate)

    def test_text_and_bindings(self):
        loc = (ROOT / "localisation/english/rt_grove_covenant_l_english.yml").read_bytes()
        self.assertTrue(loc.startswith(b"\xef\xbb\xbf"))
        keys = re.findall(r'^ (\S+):0 ".+"$', loc.decode("utf-8-sig").replace("\r", ""), re.M)
        for name in [*self.choices, "rt_grove_covenant", "rt_grove_road_crews"]:
            self.assertEqual(keys.count(name), 1)
            self.assertEqual(keys.count(name + "_desc"), 1)
        for name in re.findall(r"(?:title|text|name) = (rt_grove_\S+)", self.event):
            self.assertEqual(keys.count(name), 1)
        self.assertIn("rt_grove_road_crews = {", self.spirit)
        self.assertIn("id = rt_grove_covenant.1", self.event)
        self.assertIn("country_event = { id = rt_grove_covenant.1 }", self.choices["rt_grove_cross_boundary"])


if __name__ == "__main__":
    unittest.main()
