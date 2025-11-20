import os
from typing import List
from exception import FileOperationError, ContactNotFoundError


class Contact:
    """Класс, представляющий контакт в телефонной книге."""

    def __init__(self, name: str, phone: str, contact_id: str):
        if not all([name, phone, contact_id]):
            raise ValueError("Все поля контакта должны быть заполнены.")
        self.name = name
        self.phone = phone
        self.contact_id = contact_id.strip('!.')  # Очищаем ID

    def __str__(self):
        return f"{self.name}, {self.phone}, ID:{self.contact_id}"


class Phonebook:
    """Класс, представляющий телефонную книгу."""

    def __init__(self):
        self.contacts: List[Contact] = []

    def add_contact(self, contact: Contact) -> None:
        """Добавляет контакт в телефонную книгу."""
        self.contacts.append(contact)

    def remove_contact(self, name: str) -> None:
        """Удаляет контакт из телефонной книги по имени."""
        initial_len = len(self.contacts)
        self.contacts = [contact for contact in self.contacts if contact.name != name]
        if len(self.contacts) == initial_len:
            raise ContactNotFoundError(f"Контакт с именем '{name}' не найден.")

    def get_all_contacts(self) -> List[Contact]:
        """Возвращает все контакты."""
        return self.contacts

    def update_contact_name(self, old_name: str, new_name: str) -> None:
        """Заменяет имя контакта."""
        found = False
        for contact in self.contacts:
            if contact.name == old_name:
                contact.name = new_name
                found = True
                break
        if not found:
            raise ContactNotFoundError(f"Контакт с именем '{old_name}' не найден.")

    def display_contacts(self) -> str:
        """Возвращает строковое представление всех контактов."""
        if not self.contacts:
            return "Телефонная книга пуста."
        return "\n".join(str(contact) for contact in self.get_all_contacts())

    def save_phonebook(self, filename: str) -> None:
        """Сохраняет данные в файл."""
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                for contact in self.contacts:
                    file.write(f"{contact.name},{contact.phone},{contact.contact_id}\n")
        except Exception as e:
            raise FileOperationError(f"Ошибка при сохранении: {e}")

    def load_data_from_file(self, filename: str) -> None:
        """Загружает данные из файла."""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                for line in file:
                    name, phone, contact_id = line.strip().split(',')
                    contact = Contact(name, phone, contact_id)
                    self.contacts.append(contact)
        except FileNotFoundError:
            pass  # Файл может не существовать
        except Exception as e:
            raise FileOperationError(f"Ошибка при загрузке: {e}")


class FileHandler:
    """Класс для чтения и записи данных в файл."""

    def __init__(self, filename: str):
        self.filename = filename

    def load_data(self) -> str:
        """Загружает данные из файла."""
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                return file.read()
        except FileNotFoundError:
            return ""  # Возвращаем пустую строку, если файл не найден
        except Exception as e:
            raise FileOperationError(f"Ошибка при чтении: {e}")

    def save_data(self, data: str) -> None:
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                file.write(data)
        except Exception as e:
            raise FileOperationError(f"Ошибка при записи: {e}")

    def create_initial_data(self) -> None:
        """Создает начальные данные в файле, если он не существует."""
        if not os.path.exists(self.filename):
            try:
                with open(self.filename, 'w', encoding='utf-8') as file:
                    file.write("Alan,+7 903,907\n")
                    file.write("Alex,+7 345,907\n")
                    file.write("Alice,+7 346,9800\n")
                    file.write("Adelina,+7 367,9678\n")
            except Exception as e:
                raise FileOperationError(f"Ошибка при создании: {e}")