from __future__ import annotations

import unittest

from prompt_os.models.task import UserTask
from prompt_os.planner import Planner


class PlannerTest(unittest.TestCase):
    def test_planner_creates_expected_steps(self) -> None:
        planner = Planner()
        task = UserTask(raw_request="Generate prompts from research")
        plan = planner.create_plan(task)

        self.assertEqual(plan.task_type, "generate_from_research")
        self.assertEqual(len(plan.steps), 3)
        self.assertEqual(plan.steps[0].name, "extract_insights")
        self.assertEqual(plan.steps[1].agent_name, "prompt_engineer")
        self.assertEqual(plan.steps[2].agent_name, "critic")


if __name__ == "__main__":
    unittest.main()
