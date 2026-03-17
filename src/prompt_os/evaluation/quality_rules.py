from __future__ import annotations

from typing import List

from prompt_os.models.results import PromptArtifact


def evaluate_prompts(prompts: List[PromptArtifact]) -> List[str]:
    issues: List[str] = []

    if len(prompts) < 3:
        issues.append("Fewer than 3 prompts were generated.")

    for prompt in prompts:
        if not prompt.title.strip():
            issues.append("A prompt is missing a title.")
        if not prompt.objective.strip():
            issues.append(f"Prompt '{prompt.title}' is missing an objective.")
        if len(prompt.instructions.strip()) < 20:
            issues.append(f"Prompt '{prompt.title}' has weak instructions.")

    return issues
