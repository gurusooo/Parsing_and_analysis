from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any, Optional


class Handler(ABC):
    def __init__(self, next_handler: Optional["Handler"] = None) -> None:
        self._next = next_handler

    def set_next(self, handler: "Handler") -> "Handler":
        self._next = handler
        return handler

    def handle(self, data: Any) -> Any:
        result = self._process(data)
        if self._next is not None:
            return self._next.handle(result)
        return result

    @abstractmethod
    def _process(self, data: Any) -> Any:
        pass
