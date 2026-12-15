"""Verify the actual exchange gates and paired debits, without running HOI4."""
import re
import unittest
from validate_rt_policies import ROOT, blocks, nested_block, script


EVENTS = script("events/rt_contingent_agreements.txt")
DECISIONS = script("common/decisions/rt_contingent_agreements.txt")
OPTIONS = {
    re.search(r"name = rt_contingent\.([\w.]+)", option)[1]: option
    for kind, body in blocks(EVENTS) if kind == "country_event"
    for key, option in blocks(body) if key == "option"
}


def permitted(option, law="compact", pending="compact", subject=True, pp=25, manpower=1000,
              supplies=20, offer=True, exists=True):
    """Evaluate the final limit in the scopes of the original request or counteroffer."""
    donor = "FROM" if option == "2.accept" else "ROOT"
    flags = {f"rt_contingent_{pending}_pending"}
    if offer:
        flags.add("rt_contingent_offer")
    tokens = iter(re.findall(r"[\w.]+|[{}=>]", nested_block(OPTIONS[option], "limit")))

    def evaluate(scope, mode="AND"):
        results = []
        for key in tokens:
            if key == "}":
                break
            op, value = next(tokens), next(tokens)
            if value == "{":
                assert key in ("AND", "OR", "FROM", "has_equipment")
                results.append(evaluate("FROM" if key == "FROM" else scope, key))
            elif key == "exists":
                results.append(exists)
            elif key == "is_subject_of":
                results.append(scope == donor and value != donor and subject)
            elif key == "has_country_flag":
                results.append(scope == donor and value in flags)
            elif key == "has_idea":
                results.append(scope != donor and value == f"rt_subject_{law}")
            else:
                assert op == ">"
                amount = {"has_manpower": manpower, "has_political_power": pp,
                          "owb_support_equipment_1": supplies}[key]
                results.append((scope == donor) == (key != "has_political_power") and amount > float(value))
        return any(results) if mode == "OR" else all(results)

    return evaluate("ROOT")


class Contingents(unittest.TestCase):
    def test_request(self):
        script("common/decisions/categories/rt_contingent_agreements.txt")
        self.assertIn("target_array = subjects", DECISIONS)
        self.assertIn("rt_contingent_cooldown days = 180", DECISIONS)
        self.assertEqual(DECISIONS.count("_pending days = 45"), 2)
        self.assertNotIn("add_political_power", DECISIONS)
        for key in ("1.decline", "2.decline", "1.offer"):
            self.assertNotRegex(OPTIONS[key], r"add_(political_power|manpower|equipment)")

    def test_capacity_and_relationship(self):
        for law, size in (("compact", 500), ("quota", 1000)):
            for key, price in (("1." + law, 25), ("1.offer", 10), ("2.accept", 10)):
                args = dict(law=law, pending=law, pp=price, manpower=size)
                self.assertTrue(permitted(key, **args))
                for change in (dict(subject=False), dict(exists=False), dict(law="none"),
                               dict(pending="expired"), dict(pp=price - 0.1),
                               dict(law="quota" if law == "compact" else "compact"),
                               dict(manpower=size - 1) if price == 25 else dict(supplies=19)):
                    self.assertFalse(permitted(key, **(args | change)), (key, change))
        self.assertFalse(permitted("2.accept", offer=False))

    def test_exchange(self):
        for key, effect, amount, price in (("1.compact", "add_manpower", 500, 25),
                                           ("1.quota", "add_manpower", 1000, 25),
                                           ("2.accept", "amount", 20, 10)):
            body = OPTIONS[key]
            for field, size in ((effect, amount), ("add_political_power", price)):
                values = re.findall(rf"\b{field} = (-?\d+)", body)
                self.assertEqual(sorted(map(int, values)), [-size, size])
            self.assertIn("clr_country_flag = rt_contingent_", body)

    def test_localisation(self):
        path = ROOT / "localisation/english/rt_contingent_agreements_l_english.yml"
        self.assertTrue(path.read_bytes().startswith(b"\xef\xbb\xbf"))
        keys = re.findall(r"^ ([\w.]+):0 ", path.read_text(encoding="utf-8-sig"), re.M)
        for key in re.findall(r"(?:title|desc|name) = ([\w.]+)", EVENTS):
            self.assertEqual(keys.count(key), 1, key)


if __name__ == "__main__":
    unittest.main()
