from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class ResearchInsight:
    theme: str
    finding: str
    evidence: str
    business_value: str


@dataclass
class PromptArtifact:
    title: str
    objective: str
    instructions: str
    target_user: str


@dataclass
class CritiqueResult:
    passed: bool
    issues: List[str] = field(default_factory=list)
    score: int = 0


@dataclass
class FinalResult:
    title: str
    summary: str
    insights: List[ResearchInsight] = field(default_factory=list)
    prompts: List[PromptArtifact] = field(default_factory=list)
    critique: Dict[str, str] = field(default_factory=dict)
