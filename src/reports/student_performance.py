"""
Отчёт student-performance: студенты и средняя оценка, sorted desc по средней.
"""
from typing import Any, Dict, List
from ..data_parser import DataParser
from .base_report import BaseReport


class StudentPerformanceReport(BaseReport):
    """
    Отчёт по успеваемости студентов: имя, средняя оценка (по всем предметам).
    Сортировка: по средней desc, затем по имени asc.
    """

    def generate(self, data: Dict[str, List[int]]) -> List[List[Any]]:
        """
        Генерирует таблицу: [student_name, average_grade].
        :param data: Dict[student: list[grades]] от DataParser.
        :return: List[List[str, float]].
        """
        results = []
        for student, grades in data.items():
            if grades:  # Только студенты с оценками
                avg = sum(grades) / len(grades)
                results.append([student, round(avg, 2)])

        # Сортировка: desc по avg, asc по имени
        results.sort(key=lambda x: (-x[1], x[0]))
        return results

    @staticmethod
    def get_headers() -> List[str]:
        return ["Student Name", "Average Grade"]
