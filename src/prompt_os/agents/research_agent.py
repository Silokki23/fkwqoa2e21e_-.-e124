from __future__ import annotations

from typing import Any, Dict, List

from prompt_os.agents.base import BaseAgent
from prompt_os.models.results import ResearchInsight


class ResearchAgent(BaseAgent):
    name = "research"

    def execute(self, context: Dict[str, Any]) -> List[ResearchInsight]:
        source_text = context.get("source_text", "").strip()
        if not source_text:
            return [
                ResearchInsight(
                    theme="No Source Material",
                    finding="No source text was provided.",
                    evidence="Empty input",
                    business_value="System should request or load research material.",
                )
            ]

        preview = source_text[:500]
        return [
            ResearchInsight(
                theme="Core Idea Extraction",
                finding="The material contains reusable ideas that can be converted into structured prompts.",
                evidence=preview,
                business_value="Research can be transformed into prompt assets and products.",
            ),
            ResearchInsight(
                theme="Knowledge Reuse",
                finding="The source appears suitable for repeatable extraction and recombination.",
                evidence=preview,
                business_value="Supports scalable knowledge-to-output workflows.",
            ),
        ]
