"""
Модуль report.py
Содержит класс ReportGenerator для формирования отчётов.
"""

from datetime import datetime
from models import DiaryEntry


class ReportGenerator:
    """
    Класс, отвечающий за генерацию отчётов по записям дневника.
    """
    
    def __init__(self):
        """Конструктор класса ReportGenerator."""
        pass
    
    def generate(self, entries: list, start_date: str, end_date: str) -> str:
        """
        Генерирует текстовый отчёт за указанный период.
        
        Аргументы:
            entries (list[DiaryEntry]): Список всех записей
            start_date (str): Дата начала периода (ГГГГ-ММ-ДД)
            end_date (str): Дата окончания периода (ГГГГ-ММ-ДД)
            
        Возвращает:
            str: Текст отчёта
        """
        filtered = self._filter_by_date(entries, start_date, end_date)
        
        if not filtered:
            return f"\nНет записей за период с {start_date} по {end_date}.\n"
        
        report_lines = []
        report_lines.append("=" * 60)
        report_lines.append(f"ОТЧЁТ О ВЫПОЛНЕННЫХ РАБОТАХ")
        report_lines.append(f"Период: с {start_date} по {end_date}")
        report_lines.append("=" * 60)
        report_lines.append("")
        report_lines.append(f"{'№':<4} {'Дата':<12} {'Описание работы':<30} {'Статус':<10}")
        report_lines.append("-" * 60)
        
        for i, entry in enumerate(filtered, start=1):
            report_lines.append(
                f"{i:<4} {entry.get_date():<12} {entry.get_description():<30} {entry.get_status():<10}"
            )
        
        report_lines.append("-" * 60)
        report_lines.append(f"Всего записей: {len(filtered)}")
        report_lines.append("=" * 60)
        
        return "\n".join(report_lines)
    
    def _filter_by_date(self, entries: list, start_date: str, end_date: str) -> list:
        """
        Фильтрует записи по диапазону дат (приватный метод).
        
        Аргументы:
            entries (list[DiaryEntry]): Список записей
            start_date (str): Начальная дата
            end_date (str): Конечная дата
            
        Возвращает:
            list[DiaryEntry]: Отфильтрованный список записей
        """
        filtered = []
        for entry in entries:
            entry_date = entry.get_date()
            if start_date <= entry_date <= end_date:
                filtered.append(entry)
        return filtered
    
    def save_report_to_file(self, report_text: str, filename: str = "report.txt") -> bool:
        """
        Сохраняет отчёт в текстовый файл.
        
        Аргументы:
            report_text (str): Текст отчёта
            filename (str): Имя файла для сохранения
            
        Возвращает:
            bool: True в случае успеха, False при ошибке
        """
        try:
            # Создаём папку data, если её нет
            import os
            directory = "data"
            if not os.path.exists(directory):
                os.makedirs(directory)
            
            filepath = os.path.join(directory, filename)
            with open(filepath, 'w', encoding='utf-8') as file:
                file.write(report_text)
            return True
        except Exception:
            return False
