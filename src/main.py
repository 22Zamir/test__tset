"""
Точка входа: CLI с argparse.
KISS: минимальная логика, делегирует парсеру и отчёту.
"""
import argparse
import csv
from collections import defaultdict
from tabulate import tabulate


def calculate_student_performance(files):
    """
    Считает среднюю оценку каждого студента по всем предметам.
    Возвращает список словарей: [{'student_name': str, 'grade': float}, ...]
    """
    student_grades = defaultdict(list)

    for file_path in files:
        with open(file_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                student_name = row['student_name']
                grade = float(row['grade'])
                student_grades[student_name].append(grade)

    # Считаем среднее для каждого студента
    result = []
    for name, grades in student_grades.items():
        avg_grade = sum(grades) / len(grades)
        result.append({
            'student_name': name,
            'grade': avg_grade
        })

    # Сортируем по убыванию средней оценки
    result.sort(key=lambda x: x['grade'], reverse=True)
    return result


def main():
    parser = argparse.ArgumentParser(description="Генератор отчётов об успеваемости")
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV-файлам')
    parser.add_argument('--report', required=True, help='Название отчёта')
    args = parser.parse_args()

    # Пока поддерживаем только один отчёт
    if args.report == 'student-performance':
        data = calculate_student_performance(args.files)
        table = tabulate(
            [(item['student_name'], f"{item['grade']:.1f}") for item in data],
            headers=['student_name', 'grade'],
            tablefmt='grid',
            stralign='left',
            numalign='right'
        )
        print(table)
    else:
        print(f"Отчёт '{args.report}' не поддерживается.")


if __name__ == "__main__":
    main()
