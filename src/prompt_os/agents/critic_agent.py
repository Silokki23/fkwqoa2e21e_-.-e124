from __future__ import annotations

from typing import Any, Dict, List

from prompt_os.agents.base import BaseAgent
from prompt_os.evaluation.quality_rules import evaluate_prompts
from prompt_os.models.results import CritiqueResult, PromptArtifact


class CriticAgent(BaseAgent):
    name = "critic"

    def execute(self, context: Dict[str, Any]) -> CritiqueResult:
        prompts: List[PromptArtifact] = context.get("prompts", [])
        issues = evaluate_prompts(prompts)
        return CritiqueResult(
            passed=len(issues) == 0,
            issues=issues,
            score=max(0, 100 - len(issues) * 15),
        )
