"""
Точка входа: CLI с argparse.
KISS: минимальная логика, делегирует парсеру и отчёту.
"""
import argparse
from pathlib import Path
from tabulate import tabulate
from data_parser import DataParser
from reports import get_report_class


def main():
    parser = argparse.ArgumentParser(
        description="Анализатор успеваемости студентов из CSV-файлов."
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        type=Path,
        help="Пути к CSV-файлам (несколько разрешено)."
    )
    parser.add_argument(
        "--report",
        default="student-performance",
        help="Название отчёта (по умолчанию: student-performance)."
    )
    args = parser.parse_args()
    # Парсинг данных
    parser_obj = DataParser()
    student_grades = parser_obj.parse_files(args.files)
    # Генерация отчёта
    report_class = get_report_class(args.report)
    report = report_class(args.report)
    table_data = report.generate(student_grades)
    headers = report.get_headers()
    # Вывод
    if not table_data:
        print("Нет данных для отчёта.")
        return
    print(f"\nОтчёт: {args.report}")
    print(tabulate(table_data, headers=headers, tablefmt="grid"))


if __name__ == "__main__":
    main()
