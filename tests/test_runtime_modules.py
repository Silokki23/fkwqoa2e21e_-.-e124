from __future__ import annotations

import unittest


class RuntimeModulesTest(unittest.TestCase):
    def test_core_modules_are_importable(self) -> None:
        import prompt_os.agents
        import prompt_os.cli
        import prompt_os.orchestrator
        import prompt_os.planner
        import prompt_os.synthesis

        self.assertTrue(hasattr(prompt_os.orchestrator, "Orchestrator"))
        self.assertTrue(hasattr(prompt_os.planner, "Planner"))


if __name__ == "__main__":
    unittest.main()
