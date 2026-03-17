from __future__ import annotations

from typing import List

from prompt_os.models.results import CritiqueResult, FinalResult, PromptArtifact, ResearchInsight


class Synthesizer:
    def combine(
        self,
        insights: List[ResearchInsight],
        prompts: List[PromptArtifact],
        critique: CritiqueResult,
    ) -> FinalResult:
        return FinalResult(
            title="Prompt OS Result",
            summary="Research was converted into structured insights and reusable prompt artifacts.",
            insights=insights,
            prompts=prompts,
            critique={
                "passed": str(critique.passed),
                "score": str(critique.score),
                "issues": "; ".join(critique.issues) if critique.issues else "None",
            },
        )
