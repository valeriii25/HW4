import logging
from abc import ABC, abstractmethod
from typing import Any, Optional


logger = logging.getLogger(__name__)


class AbstractProcessor(ABC):
    """
    Абстрактный класс звена цепочки ответственности.
    """

    def __init__(self, successor: Optional['AbstractProcessor'] = None):
        self._successor = successor

    def set_successor(
            self,
            successor: 'AbstractProcessor') -> 'AbstractProcessor':
        self._successor = successor
        return successor

    @abstractmethod
    def _execute(self, data: Any) -> Any:
        """Выполняет обработку данных."""
        pass

    def process(self, data: Any) -> Any:
        result = self._execute(data)
        if self._successor:
            return self._successor.process(result)
        return result
