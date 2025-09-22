"""
Тесты для отчётов.
"""
import pytest
from src.reports.student_performance import StudentPerformanceReport
from src.reports import get_report_class


def test_student_performance_report(sample_data):
    """
    Тест генерации отчёта student-performance.
    """
    report = StudentPerformanceReport("student-performance")
    table_data = report.generate(sample_data)

    # Ожидаемый результат: Семенова (avg=4.0), Титов (4.0)
    # Сортировка: desc по avg (равны), asc по имени
    assert len(table_data) == 2
    assert table_data[0] == ["Семенова Елена", 4.0]  # Округление до 2 знаков
    assert table_data[1] == ["Титов Владислав", 4.0]


def test_student_performance_empty_grades(sample_data):
    """
    Тест: студент без оценок не включается.
    """
    empty_data = {"Пустой Студент": []}
    report = StudentPerformanceReport("student-performance")
    table_data = report.generate(empty_data)
    assert len(table_data) == 0  # Не включаем


def test_get_report_class():
    """
    Тест фабрики отчётов.
    """
    cls = get_report_class("student-performance")
    assert cls == StudentPerformanceReport
    assert issubclass(cls, BaseReport)  # Наследует от базового


def test_unknown_report():
    """
    Тест: неизвестный отчёт кидает ошибку.
    """
    with pytest.raises(ValueError, match="Неизвестный отчёт"):
        get_report_class("unknown-report")