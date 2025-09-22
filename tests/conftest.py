"""
Фикстуры для тестов.
"""
import pytest
from pathlib import Path
import tempfile
import csv
from src.data_parser import DataParser


@pytest.fixture
def sample_csv_file():
    """Фикстура: временный CSV-файл с sample-данными."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", encoding="utf-8", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["student_name", "subject", "teacher_name", "date", "grade"])
        writer.writerow(["Семенова Елена", "Английский язык", "Ковалева Анна", "2023-10-10", "5"])
        writer.writerow(["Титов Владислав", "География", "Орлов Сергей", "2023-10-12", "4"])
        writer.writerow(["Семенова Елена", "Математика", "Петрова Ольга", "2023-10-13", "3"])
        file_path = Path(f.name)
    yield file_path
    file_path.unlink()  # Cleanup


@pytest.fixture
def sample_data():
    """Фикстура: sample данные для отчётов."""
    return {
        "Семенова Елена": [5, 3],
        "Титов Владислав": [4],
    }
