"""
Registry отчётов для лёгкого добавления.
Чтобы добавить новый отчёт: создай класс, зарегистрируй здесь.
"""

from src.reports.student_performance import StudentPerformanceReport

# Registry отчетов
REPORT_REGISTRY = {
    "student-performance": StudentPerformanceReport,
    # Добавь новые: "teacher-performance": TeacherPerformanceReport,
}


def get_report_class(report_name: str):
    """Возвращает класс отчета по его имени."""
    if report_name not in REPORT_REGISTRY:
        raise ValueError(f"Неизвестный отчет: {report_name}")
    return REPORT_REGISTRY[report_name]
