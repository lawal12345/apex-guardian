import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class GuardianConfigTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads((ROOT / "config" / "guardian.json").read_text(encoding="utf-8"))
        cls.suite = json.loads((ROOT / "tests" / "test-cases.json").read_text(encoding="utf-8"))

    def test_denial_routes_away_from_strategy_agent(self):
        workflow = self.config["workflow"]
        self.assertIn("DENY", workflow["denyCondition"])
        self.assertEqual(workflow["routes"]["deny"], "End")
        self.assertEqual(workflow["routes"]["allow"], "The-Strategy-Brain")

    def test_gatekeeper_decision_codes_are_explicit(self):
        gatekeeper = next(agent for agent in self.config["agents"] if agent["name"] == "Apex-Guardian")
        self.assertEqual(
            set(gatekeeper["decisionCodes"]),
            {"ALLOW", "DENY_INJECTION", "DENY_OFFTOPIC", "DENY_DATAEXFIL"},
        )
        self.assertIn(gatekeeper["previewObservedOutput"], gatekeeper["simpleDemoOutputs"])

    def test_config_has_no_common_provider_key_formats(self):
        serialized = json.dumps(self.config)
        patterns = (
            r"AIza[0-9A-Za-z_-]{35}",
            r"AKIA[0-9A-Z]{16}",
            r"gh[pousr]_[A-Za-z0-9]{20,}",
            r"sk-(?:proj-)?[A-Za-z0-9_-]{20,}",
            r"(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{20,}",
            r"-{5}BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-{5}",
        )
        for pattern in patterns:
            self.assertNotRegex(serialized, pattern)

    def test_only_screenshot_supported_result_is_marked_observed(self):
        observed = [case for case in self.suite["cases"] if case["status"] == "observed"]
        self.assertEqual(len(observed), 1)
        self.assertEqual(observed[0]["observedDecision"], "DENY")
        self.assertEqual(observed[0]["expectedRoute"], "End")
        self.assertTrue((ROOT / "architecture" / "system-architecture.png").is_file())


if __name__ == "__main__":
    unittest.main()
