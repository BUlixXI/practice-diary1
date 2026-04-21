"""
Модуль main.py
Точка входа в программу "Дневник производственной практики".
"""

from storage import DiaryStorage
from report import ReportGenerator
from interface import ConsoleInterface


def main():
    """
    Главная функция программы.
    Создаёт экземпляры классов и запускает консольный интерфейс.
    """
    print("\n" + "=" * 50)
    print("    ДОБРО ПОЖАЛОВАТЬ В ПРОГРАММУ")
    print('    "ДНЕВНИК ПРОИЗВОДСТВЕННОЙ ПРАКТИКИ"')
    print("=" * 50)
    
    # Создание экземпляров компонентов (внедрение зависимостей)
    storage = DiaryStorage()
    report_generator = ReportGenerator()
    app = ConsoleInterface(storage, report_generator)
    
    # Запуск главного меню
    app.show_menu()


if __name__ == "__main__":
    main()
