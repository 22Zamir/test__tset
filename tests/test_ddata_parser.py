"""Тесты
для
DataParser."""

import pytest
from pathlib import Path
from src.data_parser import DataParser


def test_parse_single_file(sample_csv_file):
    parser = DataParser()
    data = parser.parse_files([sample_csv_file])
    assert data == {
        "Семенова Елена": [5, 3],
        "Титов Владислав": [4],
    }
    assert len(data) == 2


def test_parse_multiple_files(sample_csv_file):
    # Создаём второй файл
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", encoding="utf-8", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["student_name", "subject", "teacher_name", "date", "grade"])
        writer.writerow(["Семенова Елена", "Физика", "Сидоров Иван", "2023-10-14", "4"])
        second_file = Path(f.name)

    parser = DataParser()
    data = parser.parse_files([sample_csv_file, second_file])
    assert data["Семенова Елена"] == [5, 3, 4]  # Агрегация
    second_file.unlink()


def test_invalid_file():
    invalid_path = Path("nonexistent.csv")
    parser = DataParser()
    with pytest.raises(FileNotFoundError):
        parser.parse_files([invalid_path])


def test_invalid_headers(sample_csv_file):
    # Модифицируем файл с неверными заголовками
    with open(sample_csv_file, "w", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["wrong_header", "subject", "teacher_name", "date", "grade"])  # Неверный
        writer.writerow(["Семенова Елена", "Английский язык", "Ковалева Анна", "2023-10-10", "5"])

    parser = DataParser()
    with pytest.raises(ValueError, match="Неверные заголовки"):
        parser.parse_files([sample_csv_file])


def test_invalid_grade(sample_csv_file):
    # Модифицируем grade на "abc"
    with open(sample_csv_file, "w", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["student_name", "subject", "teacher_name", "date", "grade"])
        writer.writerow(["Семенова Елена", "Английский язык", "Ковалева Анна", "2023-10-10", "abc"])

    parser = DataParser()
    data = parser.parse_files([sample_csv_file])
    assert "Семенова Елена" not in data  # Пропущено с предупреждением (но тест проверяет отсутствие)
