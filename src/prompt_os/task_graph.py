from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class TaskNode:
    id: str
    agent_name: str
    instruction: str
    depends_on: list[str] = field(default_factory=list)
