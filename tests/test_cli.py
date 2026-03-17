from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from prompt_os.cli import run_generate_from_research
from prompt_os.models.results import FinalResult, PromptArtifact, ResearchInsight


class CapturingOrchestrator:
    def __init__(self) -> None:
        self.last_task = None

    def run(self, task):
        self.last_task = task
        return FinalResult(
            title="Prompt OS Result",
            summary=f"request={task.raw_request}",
            insights=[ResearchInsight("theme", "finding", task.source_text[:10], "value")],
            prompts=[PromptArtifact("P", "O", "instructions long enough", "U")],
            critique={"passed": "True", "score": "100", "issues": "None"},
        )


class CliFlowTest(unittest.TestCase):
    def test_run_generate_from_research_builds_task_and_calls_orchestrator(self) -> None:
        orchestrator = CapturingOrchestrator()
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "research.txt"
            p.write_text("research body", encoding="utf-8")

            rendered = run_generate_from_research(
                input_file=str(p),
                request="Generate prompts from research",
                orchestrator=orchestrator,
            )

        self.assertIsNotNone(orchestrator.last_task)
        self.assertEqual(orchestrator.last_task.raw_request, "Generate prompts from research")
        self.assertEqual(orchestrator.last_task.source_text, "research body")
        self.assertIn("# Prompt OS Result", rendered)
        self.assertIn("## Prompts", rendered)


if __name__ == "__main__":
    unittest.main()
