"""
Базовый класс для отчётов.
Open-Closed: наследуй для новых отчётов.
"""
from abc import ABC, abstractmethod
from typing import Dict, List, Any
from pathlib import Path


class BaseReport(ABC):
    """
    Абстрактный базовый класс отчёта.
    """

    def __init__(self, report_name: str):
        self.name = report_name

    @abstractmethod
    def generate(self, data: Dict[str, Any]) -> List[List[Any]]:
        """
        Генерирует данные для таблицы (list of rows).
        :param data: Агрегированные данные (например, student_grades).
        :return: List[List[Any]] — строки таблицы (без заголовков).
        """
        pass

    @staticmethod
    @abstractmethod
    def get_headers() -> List[str]:
        """
        Возвращает заголовки таблицы.
        :return: List[str].
        """
        pass
