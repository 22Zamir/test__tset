"""
Модуль для парсинга CSV-файлов с данными об успеваемости.
Собирает данные в словарь: student_name -> list of grades (int).
Single Responsibility: только чтение и извлечение оценок.
"""
import csv
from collections import defaultdict
from datetime import datetime
from typing import Dict, List
from pathlib import Path


class DataParser:
    """
    Парсер данных из CSV-файлов.
    Обрабатывает несколько файлов, агрегирует оценки по студентам.
    """
    EXPECTED_HEADERS = {
        "student_name", "subject", "teacher_name", "date", "grade"
    }

    def __init__(self):
        self.student_grades: Dict[str, List[int]] = defaultdict(list)

    def parse_files(self, file_paths: List[Path]) -> Dict[str, List[int]]:
        """
        Парсит все указанные CSV-файлы и возвращает агрегированные данные.
        :param file_paths: Список путей к CSV-файлам.
        :return: Dict[student_name: list[grades]].
        :raises FileNotFoundError: Если файл не найден.
        :raises ValueError: Если заголовки неверные или grade не int.
        """
        for file_path in file_paths:
            if not file_path.exists():
                raise FileNotFoundError(f"Файл не найден: {file_path}")

            with open(file_path, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                # Проверка заголовков
                if set(reader.fieldnames) != self.EXPECTED_HEADERS:
                    raise ValueError(f"Неверные заголовки в {file_path}: ожидались {self.EXPECTED_HEADERS}")

                for row in reader:
                    student = row["student_name"].strip()
                    if not student:
                        continue  # Пропускаем пустые строки

                    try:
                        grade = int(row["grade"].strip())
                        if 1 <= grade <= 5:
                            self.student_grades[student].append(grade)
                        else:
                            print(f"Предупреждение: неверная оценка {grade} для {student}, пропускаем.")
                    except ValueError:
                        print(f"Предупреждение: неверная оценка '{row['grade']}' для {student}, пропускаем.")

                    # Парсим дату для полноты (не используется в отчёте)
                    try:
                        datetime.strptime(row["date"].strip(), "%Y-%m-%d")
                    except ValueError:
                        print(f"Предупреждение: неверная дата '{row['date']}' в строке для {student}.")

        return dict(self.student_grades)  # Возвращаем копию без defaultdict
