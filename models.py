"""
Модуль models.py
Содержит класс DiaryEntry — модель данных для записи дневника практики.
"""

class DiaryEntry:
    """
    Класс, представляющий одну запись дневника практики.
    
    Атрибуты:
        date (str): Дата выполнения работы в формате ГГГГ-ММ-ДД
        work_description (str): Описание выполненной работы
        status (str): Статус выполнения (по умолчанию "Выполнено")
    """
    
    def __init__(self, date: str, description: str, status: str = "Выполнено"):
        """
        Конструктор класса DiaryEntry.
        
        Аргументы:
            date (str): Дата выполнения работы
            description (str): Описание выполненной работы
            status (str): Статус выполнения (необязательный, по умолчанию "Выполнено")
        """
        self._date = date
        self._work_description = description
        self._status = status
    
    # Геттеры
    def get_date(self) -> str:
        """Возвращает дату записи."""
        return self._date
    
    def get_description(self) -> str:
        """Возвращает описание работы."""
        return self._work_description
    
    def get_status(self) -> str:
        """Возвращает статус выполнения."""
        return self._status
    
    # Сеттеры
    def set_date(self, date: str) -> None:
        """Устанавливает новую дату записи."""
        self._date = date
    
    def set_description(self, description: str) -> None:
        """Устанавливает новое описание работы."""
        self._work_description = description
    
    def set_status(self, status: str) -> None:
        """Устанавливает новый статус выполнения."""
        self._status = status
    
    def to_dict(self) -> dict:
        """
        Преобразует объект DiaryEntry в словарь.
        
        Возвращает:
            dict: Словарь с ключами 'date', 'work_description', 'status'
        """
        return {
            'date': self._date,
            'work_description': self._work_description,
            'status': self._status
        }
    
    def __str__(self) -> str:
        """Строковое представление записи (для удобного вывода)."""
        return f"{self._date} | {self._work_description} | {self._status}"
