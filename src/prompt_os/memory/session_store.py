from __future__ import annotations

from typing import Any, Dict


class SessionStore:
    def __init__(self) -> None:
        self._data: Dict[str, Any] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value

    def all(self) -> Dict[str, Any]:
        return dict(self._data)
