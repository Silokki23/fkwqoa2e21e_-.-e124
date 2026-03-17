from __future__ import annotations

from typing import Any, Dict, List

from prompt_os.agents.base import BaseAgent
from prompt_os.models.results import PromptArtifact, ResearchInsight


class PromptEngineerAgent(BaseAgent):
    name = "prompt_engineer"

    def execute(self, context: Dict[str, Any]) -> List[PromptArtifact]:
        insights: List[ResearchInsight] = context.get("insights", [])
        themes = [i.theme for i in insights] or ["General Research"]

        return [
            PromptArtifact(
                title="MULTI-AGENT RESEARCH PROMPT",
                objective="Turn source material into structured, reusable findings.",
                instructions=(
                    "Read source material, extract major themes, identify reusable insights, "
                    "and present actionable outputs."
                ),
                target_user="Researchers, founders, and knowledge workers",
            ),
            PromptArtifact(
                title="TREE-OF-THOUGHT IDEATION",
                objective=f"Expand themes such as {', '.join(themes[:2])} into multiple solution paths.",
                instructions="Generate alternatives, evaluate impact/difficulty/scalability/risk, and select best path.",
                target_user="Strategists and problem-solvers",
            ),
            PromptArtifact(
                title="AI BUSINESS GENERATOR",
                objective="Convert research insights into product and monetization opportunities.",
                instructions="Produce business ideas, automation systems, and scalable startup angles.",
                target_user="Entrepreneurs and consultants",
            ),
        ]
