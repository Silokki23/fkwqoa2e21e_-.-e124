from __future__ import annotations

import unittest

from prompt_os.models.task import UserTask
from prompt_os.orchestrator import Orchestrator
from prompt_os.synthesis.renderers import MarkdownRenderer


class EndToEndTest(unittest.TestCase):
    def test_orchestrator_end_to_end_generation(self) -> None:
        orchestrator = Orchestrator()
        task = UserTask(
            raw_request="Generate prompts from research",
            source_text="This document explains AI workflows and productization.",
        )
        result = orchestrator.run(task)
        rendered = MarkdownRenderer().render(result)

        self.assertEqual(result.title, "Prompt OS Result")
        self.assertIn("MULTI-AGENT RESEARCH PROMPT", rendered)
        self.assertIn("## Insights", rendered)
        self.assertIn("## Prompts", rendered)
        self.assertIn("## Critique", rendered)


if __name__ == "__main__":
    unittest.main()
