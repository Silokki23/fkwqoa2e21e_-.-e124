from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class TaskStep:
    name: str
    agent_name: str
    instruction: str
    depends_on: List[str] = field(default_factory=list)


@dataclass
class TaskPlan:
    task_type: str
    steps: List[TaskStep]


@dataclass
class UserTask:
    raw_request: str
    source_text: str = ""
    metadata: Dict[str, str] = field(default_factory=dict)
