"""
Тесты для отчётов.
"""
# tests/test_main.py
import pytest
from src.main import calculate_student_performance
import tempfile
import csv


def test_calculate_student_performance():
    # Создаём временный CSV-файл
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['student_name', 'subject', 'teacher_name', 'date', 'grade'])
        writer.writeheader()
        writer.writerow(
            {'student_name': 'Иванов Алексей', 'subject': 'Математика', 'teacher_name': 'Петров', 'date': '2023-10-01',
             'grade': '4.5'})
        writer.writerow(
            {'student_name': 'Иванов Алексей', 'subject': 'Физика', 'teacher_name': 'Сидоров', 'date': '2023-10-02',
             'grade': '4.7'})
        writer.writerow(
            {'student_name': 'Власова Алина', 'subject': 'Химия', 'teacher_name': 'Кузнецова', 'date': '2023-10-03',
             'grade': '5.0'})
        temp_file = f.name

    result = calculate_student_performance([temp_file])

    assert len(result) == 2
    assert result[0]['student_name'] == 'Власова Алина'
    assert result[0]['grade'] == 5.0
    assert result[1]['student_name'] == 'Иванов Алексей'
    assert abs(result[1]['grade'] - 4.6) < 0.01  # (4.5 + 4.7) / 2 = 4.6
