"""
Модуль storage.py
Содержит класс DiaryStorage для работы с JSON-файлом хранения данных.
"""

import json
import os
from models import DiaryEntry


class DiaryStorage:
    """
    Класс, отвечающий за сохранение и загрузку записей дневника.
    
    Атрибуты:
        _file_path (str): Путь к JSON-файлу с данными
    """
    
    def __init__(self, file_path: str = "data/diary.json"):
        """
        Конструктор класса DiaryStorage.
        
        Аргументы:
            file_path (str): Путь к файлу данных (по умолчанию "data/diary.json")
        """
        self._file_path = file_path
        self._ensure_data_directory()
    
    def _ensure_data_directory(self) -> None:
        """Создаёт папку для данных, если она не существует."""
        directory = os.path.dirname(self._file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
    
    def load_entries(self) -> list:
        """
        Загружает записи из JSON-файла.
        
        Возвращает:
            list[DiaryEntry]: Список объектов DiaryEntry
        """
        if not os.path.exists(self._file_path):
            return []
        
        try:
            with open(self._file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                entries = []
                for item in data:
                    entry = DiaryEntry(
                        date=item['date'],
                        description=item['work_description'],
                        status=item['status']
                    )
                    entries.append(entry)
                return entries
        except (json.JSONDecodeError, KeyError):
            # Если файл повреждён, возвращаем пустой список
            return []
    
    def save_entries(self, entries: list) -> bool:
        """
        Сохраняет записи в JSON-файл.
        
        Аргументы:
            entries (list[DiaryEntry]): Список объектов DiaryEntry
            
        Возвращает:
            bool: True в случае успеха, False при ошибке
        """
        try:
            data = [entry.to_dict() for entry in entries]
            with open(self._file_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return True
        except Exception:
            return False
    
    def add_entry(self, entry: DiaryEntry) -> bool:
        """
        Добавляет новую запись в хранилище.
        
        Аргументы:
            entry (DiaryEntry): Объект записи для добавления
            
        Возвращает:
            bool: True в случае успеха, False при ошибке
        """
        entries = self.load_entries()
        entries.append(entry)
        return self.save_entries(entries)
    
    def delete_entry(self, index: int) -> bool:
        """
        Удаляет запись по индексу.
        
        Аргументы:
            index (int): Индекс записи для удаления
            
        Возвращает:
            bool: True в случае успеха, False при ошибке
        """
        entries = self.load_entries()
        if 0 <= index < len(entries):
            del entries[index]
            return self.save_entries(entries)
        return False
    
    def update_entry(self, index: int, new_entry: DiaryEntry) -> bool:
        """
        Обновляет запись по индексу.
        
        Аргументы:
            index (int): Индекс записи для обновления
            new_entry (DiaryEntry): Новая запись
            
        Возвращает:
            bool: True в случае успеха, False при ошибке
        """
        entries = self.load_entries()
        if 0 <= index < len(entries):
            entries[index] = new_entry
            return self.save_entries(entries)
        return False
    
    def get_entries_count(self) -> int:
        """Возвращает количество записей в хранилище."""
        return len(self.load_entries())
