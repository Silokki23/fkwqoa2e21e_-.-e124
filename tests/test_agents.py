from __future__ import annotations

import unittest

from prompt_os.agents.critic_agent import CriticAgent
from prompt_os.agents.prompt_engineer_agent import PromptEngineerAgent
from prompt_os.agents.research_agent import ResearchAgent


class AgentsTest(unittest.TestCase):
    def test_research_agent_returns_insights(self) -> None:
        result = ResearchAgent().execute({"source_text": "Reusable AI workflows from research."})
        self.assertGreaterEqual(len(result), 1)
        self.assertTrue(result[0].theme)

    def test_prompt_engineer_returns_three_prompts(self) -> None:
        research = ResearchAgent().execute({"source_text": "AI systems turn research into products."})
        prompts = PromptEngineerAgent().execute({"insights": research})
        self.assertGreaterEqual(len(prompts), 3)
        titles = [p.title for p in prompts]
        self.assertIn("MULTI-AGENT RESEARCH PROMPT", titles)

    def test_critic_scores_prompt_output(self) -> None:
        research = ResearchAgent().execute({"source_text": "Structured prompt systems create reusable outputs."})
        prompts = PromptEngineerAgent().execute({"insights": research})
        critique = CriticAgent().execute({"prompts": prompts})
        self.assertGreaterEqual(critique.score, 0)
        self.assertTrue(critique.passed)


if __name__ == "__main__":
    unittest.main()
