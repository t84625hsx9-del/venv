import pytest
import os
from unittest.mock import Mock
#import sys  # удаляем sys

# Добавляем текущую директорию в путь поиска модулей
#sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))) # УДАЛЯЕМ ЭТО

# Импортируем после добавления пути
from model import Phonebook, Contact, FileHandler
from exception import ContactNotFoundError, FileOperationError

@pytest.fixture
def phonebook():
    """Создание фикстуры для Phonebook."""
    return Phonebook()

def test_add_contact(phonebook):
    """Тестируем добавление контакта."""
    contact = Contact("Alice", "+1234567890", "001")
    phonebook.add_contact(contact)
    assert len(phonebook.get_all_contacts()) == 1
    assert phonebook.get_all_contacts()[0].name == "Alice"

def test_search_contact_by_name(phonebook):
    """Тестируем поиск контакта по имени."""
    contact = Contact("Bob", "+0987654321", "002")
    phonebook.add_contact(contact)
    contacts = phonebook.get_all_contacts()
    found_contacts = [c for c in contacts if c.name == "Bob"]
    assert len(found_contacts) == 1
    assert found_contacts[0].phone == "+0987654321"

def test_update_contact(phonebook):
    """Тестируем изменение имени контакта."""
    phonebook.add_contact(Contact("Charlie", "+1112223333", "003"))
    phonebook.update_contact_name("Charlie", "Charles")
    updated_contact = phonebook.get_all_contacts()[0]
    assert updated_contact.name == "Charles"

def test_remove_contact(phonebook):
    """Тестируем удаление контакта."""
    phonebook.add_contact(Contact("Dave", "+4445556666", "004"))
    phonebook.remove_contact("Dave")
    assert len(phonebook.get_all_contacts()) == 0

def test_remove_nonexistent_contact(phonebook):
    """Тестируем удаление несуществующего контакта."""
    with pytest.raises(ContactNotFoundError):
        phonebook.remove_contact("Nonexistent")

def test_update_nonexistent_contact(phonebook):
    """Тестируем изменение имени несуществующего контакта."""
    with pytest.raises(ContactNotFoundError):
        phonebook.update_contact_name("Nonexistent", "NewName")

def test_add_empty_contact():
    """Тестируем добавление пустого контакта."""
    phonebook = Phonebook()
    with pytest.raises(ValueError):
        Contact("", "", "")  # Попытка создания пустого контакта должна вызвать ValueError


def test_search_nonexistent_contact(phonebook):
    """Тестируем поиск несуществующего контакта."""
    phonebook.add_contact(Contact("Alice", "+1234567890", "001"))
    contacts = phonebook.get_all_contacts()
    found_contacts = [c for c in contacts if c.name == "Nonexistent"]
    assert len(found_contacts) == 0

@pytest.mark.parametrize("name, expected", [
    ("Alice", True),
    ("Bob", False),
])
def test_search_contacts_parametrized(phonebook, name, expected):
    """Параметризованный тест для поиска контактов."""
    phonebook.add_contact(Contact("Alice", "+1234567890", "001"))
    contacts = phonebook.get_all_contacts()
    result = any(c.name == name for c in contacts)
    assert result == expected

def test_phone_number_formats(phonebook):
    """Тестируем различные форматы номеров телефона."""
    # Тестируем разные форматы
    test_cases = [
        ("Eve", "+7778889999", "005"),
        ("Frank", "777-888-9999", "006"),
        ("Grace", "7778889999", "007"),
    ]

    for name, phone, contact_id in test_cases:
        contact = Contact(name, phone, contact_id)
        phonebook.add_contact(contact)

    assert len(phonebook.get_all_contacts()) == 3

def test_file_operations(tmp_path):
    """Тестируем работу с файлом: сохранение и загрузка."""
    # Создаем тестовый файл
    test_file = tmp_path / "test_phonebook.txt"

    # Создаем контакты
    phonebook = Phonebook()
    contact = Contact("Alice", "+1234567890", "001")
    phonebook.add_contact(contact)

    # Сохраняем в файл
    phonebook.save_phonebook(str(test_file))

    # Проверяем, что файл создан
    assert test_file.exists()
    assert test_file.read_text().strip() != ""

    # Создаем новый phonebook и загружаем данные
    new_phonebook = Phonebook()
    new_phonebook.load_data_from_file(str(test_file))

    assert len(new_phonebook.get_all_contacts()) == 1
    assert new_phonebook.get_all_contacts()[0].name == "Alice"

def test_invalid_file_load(tmp_path):
    """Тестируем загрузку из некорректного файла."""
    test_file = tmp_path / "invalid.txt"
    test_file.write_text("invalid data")

    phonebook = Phonebook()
    with pytest.raises(FileOperationError):
        phonebook.load_data_from_file(str(test_file))

def test_boundary_empty_phonebook():
    """Тестируем граничное условие: пустой справочник."""
    phonebook = Phonebook()
    assert len(phonebook.get_all_contacts()) == 0

def test_duplicate_contact_name(phonebook):
    """Тестируем добавление контакта с дублирующимся именем."""
    phonebook.add_contact(Contact("Alice", "+1234567890", "001"))
    phonebook.add_contact(Contact("Alice", "+0987654321", "002"))

    # Проверяем, что оба контакта добавлены
    alice_contacts = [c for c in phonebook.get_all_contacts() if c.name == "Alice"]
    assert len(alice_contacts) == 2
    assert alice_contacts[0].phone != alice_contacts[1].phone

# Если файл запускается напрямую
if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
