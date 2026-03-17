from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAgent(ABC):
    name: str = "base"

    @abstractmethod
    def execute(self, context: Dict[str, Any]) -> Any:
        raise NotImplementedError
