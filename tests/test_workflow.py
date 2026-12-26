from __future__ import annotations

import unittest
from pathlib import Path

import yaml


class DailyPulseWorkflowTests(unittest.TestCase):
    def test_feishu_failure_does_not_skip_data_commit(self) -> None:
        workflow = yaml.safe_load(
            Path(".github/workflows/daily-pulse.yml").read_text(encoding="utf-8")
        )
        steps = workflow["jobs"]["pulse"]["steps"]
        names = [step.get("name") for step in steps]
        notify = next(step for step in steps if step.get("name") == "Notify Feishu")
        commit = next(step for step in steps if step.get("name") == "Commit data")

        self.assertLess(names.index("Notify Feishu"), names.index("Commit data"))
        self.assertTrue(
            notify.get("continue-on-error") is True,
            "Notify Feishu must not block Commit data when Feishu fails",
        )


if __name__ == "__main__":
    unittest.main()
