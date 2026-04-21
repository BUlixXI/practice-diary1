"""
Модуль interface.py
Содержит класс ConsoleInterface для взаимодействия с пользователем.
"""

from datetime import datetime
from models import DiaryEntry
from storage import DiaryStorage
from report import ReportGenerator


class ConsoleInterface:
    """
    Класс, отвечающий за консольный интерфейс программы.
    
    Атрибуты:
        _storage (DiaryStorage): Объект для работы с хранилищем
        _report_generator (ReportGenerator): Объект для генерации отчётов
    """
    
    def __init__(self, storage: DiaryStorage, report_generator: ReportGenerator):
        """
        Конструктор класса ConsoleInterface.
        
        Аргументы:
            storage (DiaryStorage): Объект хранилища данных
            report_generator (ReportGenerator): Объект генератора отчётов
        """
        self._storage = storage
        self._report_generator = report_generator
    
    def show_menu(self) -> None:
        """Отображает главное меню и обрабатывает выбор пользователя."""
        while True:
            self._print_menu()
            choice = input("\nВыберите действие (1-6): ").strip()
            
            if choice == '1':
                self._add_entry_ui()
            elif choice == '2':
                self._list_entries_ui()
            elif choice == '3':
                self._edit_entry_ui()
            elif choice == '4':
                self._delete_entry_ui()
            elif choice == '5':
                self._generate_report_ui()
            elif choice == '6':
                print("\nДо свидания! Программа завершена.")
                break
            else:
                print("\nОшибка: неверный выбор. Пожалуйста, введите число от 1 до 6.")
            
            self._wait_for_enter()
    
    def _print_menu(self) -> None:
        """Выводит главное меню на экран."""
        print("\n" + "=" * 40)
        print("    ДНЕВНИК ПРОИЗВОДСТВЕННОЙ ПРАКТИКИ")
        print("=" * 40)
        print("1. Добавить запись")
        print("2. Показать все записи")
        print("3. Редактировать запись")
        print("4. Удалить запись")
        print("5. Сформировать отчёт")
        print("6. Выход")
        print("-" * 40)
    
    def _add_entry_ui(self) -> None:
        """Интерфейс добавления новой записи."""
        print("\n--- ДОБАВЛЕНИЕ НОВОЙ ЗАПИСИ ---")
        
        date = self._get_valid_date("Введите дату (ГГГГ-ММ-ДД): ")
        if date is None:
            print("Операция отменена.")
            return
        
        description = self._get_non_empty_string("Введите описание работы: ")
        if description is None:
            print("Операция отменена.")
            return
        
        entry = DiaryEntry(date, description)
        if self._storage.add_entry(entry):
            print("\n✓ Запись успешно добавлена!")
        else:
            print("\n✗ Ошибка при добавлении записи.")
    
    def _list_entries_ui(self) -> None:
        """Интерфейс отображения всех записей."""
        print("\n--- СПИСОК ЗАПИСЕЙ ---")
        entries = self._storage.load_entries()
        
        if not entries:
            print("Дневник пуст. Добавьте первую запись!")
            return
        
        print("\n" + "-" * 70)
        print(f"{'№':<4} {'Дата':<12} {'Описание работы':<40} {'Статус':<10}")
        print("-" * 70)
        
        for i, entry in enumerate(entries, start=1):
            print(f"{i:<4} {entry.get_date():<12} {entry.get_description():<40} {entry.get_status():<10}")
        
        print("-" * 70)
        print(f"Всего записей: {len(entries)}")
    
    def _edit_entry_ui(self) -> None:
        """Интерфейс редактирования записи."""
        print("\n--- РЕДАКТИРОВАНИЕ ЗАПИСИ ---")
        entries = self._storage.load_entries()
        
        if not entries:
            print("Дневник пуст. Нечего редактировать.")
            return
        
        self._list_entries_ui()
        
        try:
            index = int(input("\nВведите номер записи для редактирования: ")) - 1
            if 0 <= index < len(entries):
                old_entry = entries[index]
                print(f"\nТекущая дата: {old_entry.get_date()}")
                new_date = self._get_valid_date("Введите новую дату (ГГГГ-ММ-ДД) или Enter для пропуска: ", allow_empty=True)
                
                print(f"Текущее описание: {old_entry.get_description()}")
                new_description = self._get_non_empty_string("Введите новое описание (или Enter для пропуска): ", allow_empty=True)
                
                new_status = old_entry.get_status()
                print(f"Текущий статус: {new_status}")
                status_input = input("Введите новый статус (Выполнено/В процессе/Отложено) или Enter для пропуска: ").strip()
                if status_input:
                    new_status = status_input
                
                # Создаём обновлённую запись
                final_date = new_date if new_date else old_entry.get_date()
                final_description = new_description if new_description else old_entry.get_description()
                
                new_entry = DiaryEntry(final_date, final_description, new_status)
                
                if self._storage.update_entry(index, new_entry):
                    print("\n✓ Запись успешно обновлена!")
                else:
                    print("\n✗ Ошибка при обновлении записи.")
            else:
                print("\n✗ Неверный номер записи.")
        except ValueError:
            print("\n✗ Ошибка: введите числовое значение.")
    
    def _delete_entry_ui(self) -> None:
        """Интерфейс удаления записи."""
        print("\n--- УДАЛЕНИЕ ЗАПИСИ ---")
        entries = self._storage.load_entries()
        
        if not entries:
            print("Дневник пуст. Нечего удалять.")
            return
        
        self._list_entries_ui()
        
        try:
            index = int(input("\nВведите номер записи для удаления: ")) - 1
            if 0 <= index < len(entries):
                confirm = input(f"Вы уверены, что хотите удалить запись '{entries[index].get_description()}'? (да/нет): ").strip().lower()
                if confirm in ['да', 'yes', 'y', 'д']:
                    if self._storage.delete_entry(index):
                        print("\n✓ Запись успешно удалена!")
                    else:
                        print("\n✗ Ошибка при удалении записи.")
                else:
                    print("Удаление отменено.")
            else:
                print("\n✗ Неверный номер записи.")
        except ValueError:
            print("\n✗ Ошибка: введите числовое значение.")
    
    def _generate_report_ui(self) -> None:
        """Интерфейс формирования отчёта."""
        print("\n--- ФОРМИРОВАНИЕ ОТЧЁТА ---")
        entries = self._storage.load_entries()
        
        if not entries:
            print("Дневник пуст. Нечего выводить в отчёт.")
            return
        
        print("Введите период для формирования отчёта:")
        start_date = self._get_valid_date("Дата начала (ГГГГ-ММ-ДД): ")
        if start_date is None:
            print("Операция отменена.")
            return
        
        end_date = self._get_valid_date("Дата окончания (ГГГГ-ММ-ДД): ")
        if end_date is None:
            print("Операция отменена.")
            return
        
        if start_date > end_date:
            print("\n✗ Ошибка: дата начала не может быть позже даты окончания.")
            return
        
        report = self._report_generator.generate(entries, start_date, end_date)
        print(report)
        
        # Сохраняем отчёт в файл
        if self._report_generator.save_report_to_file(report):
            print("\n✓ Отчёт сохранён в файл data/report.txt")
    
    def _get_valid_date(self, prompt: str, allow_empty: bool = False) -> str:
        """
        Запрашивает у пользователя дату и проверяет её корректность.
        
        Аргументы:
            prompt (str): Текст приглашения для ввода
            allow_empty (bool): Разрешить ли пустой ввод
            
        Возвращает:
            str: Валидная дата, None при отмене
        """
        while True:
            date_str = input(prompt).strip()
            
            if allow_empty and date_str == "":
                return None
            
            if not date_str:
                print("Дата не может быть пустой.")
                continue
            
            try:
                # Проверка формата
                date_obj = datetime.strptime(date_str, "%Y-%m-%d")
                
                # Проверка, что дата не будущая
                if date_obj.date() > datetime.now().date():
                    print("Ошибка: дата не может быть будущей.")
                    continue
                
                return date_str
            except ValueError:
                print("Ошибка: неверный формат даты. Используйте ГГГГ-ММ-ДД (например, 2026-04-10)")
    
    def _get_non_empty_string(self, prompt: str, allow_empty: bool = False) -> str:
        """
        Запрашивает у пользователя строку и проверяет, что она не пустая.
        
        Аргументы:
            prompt (str): Текст приглашения для ввода
            allow_empty (bool): Разрешить ли пустой ввод
            
        Возвращает:
            str: Введённая строка, None при отмене
        """
        while True:
            value = input(prompt).strip()
            
            if allow_empty and value == "":
                return None
            
            if value:
                return value
            
            print("Описание не может быть пустым.")
    
    def _wait_for_enter(self) -> None:
        """Ожидает нажатия клавиши Enter."""
        input("\nНажмите Enter для продолжения...")
