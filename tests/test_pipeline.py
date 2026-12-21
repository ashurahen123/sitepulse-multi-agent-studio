"""Unit tests for SitePulse 4-Agent orchestration & 6-gate self-verification."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import app


class TestSitePulseAgents(unittest.TestCase):
    def test_strategist_builder_and_six_gate_verification(self) -> None:
        job = {"id": "test001", "trace": [], "stage": "init"}
        mock_audit = {
            "url": "https://example-auto.test",
            "detected_name": "Summit Auto Repair",
            "detected_phone": "(614) 555-0199",
            "reachable": True,
            "load_seconds": 3.4,
            "source_kb": 140.2,
            "https_ok": True,
            "has_viewport": False,
            "has_schema": False,
            "bloated_cms": True,
            "legacy_year": "2015",
            "baseline_score": 39,
            "projected_score": 97,
            "issues": ["Missing <meta name='viewport'>", "Slow mobile response (3.4s)"],
        }
        plan = app.agent2_strategist(job, mock_audit, "auto", "Columbus, OH", "gemini", "")
        parsed_schema = json.loads(plan["schema_json_ld"])
        self.assertEqual(parsed_schema["@type"], "LocalBusiness")
        self.assertEqual(parsed_schema["name"], "Summit Auto Repair")

        html_out = app.agent3_synthesize_and_verify(job, mock_audit, plan)
        self.assertTrue(job["verification"]["all_passed"])
        self.assertEqual(job["verification"]["passed_count"], 6)
        self.assertLess(job["verification"]["payload_kb"], 10.0)
        self.assertIn("Summit Auto Repair", html_out)

        pitch = app.agent4_orchestrate_delivery(job, mock_audit, plan, "gemini", "")
        self.assertIn("Summit Auto Repair", pitch)
        self.assertIn("39/100", pitch)
        self.assertGreaterEqual(len(job["trace"]), 3)


if __name__ == "__main__":
    unittest.main()
