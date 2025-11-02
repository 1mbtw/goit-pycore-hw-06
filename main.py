from collections import UserDict


class Field:
    """Базове поле запису"""
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Обов’язкове поле — ім’я контакту"""
    def __init__(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Ім’я не може бути порожнім")
        super().__init__(value)


class Phone(Field):
    """Поле телефону. Перевірка: 10 цифр"""
    def __init__(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Телефон має містити рівно 10 цифр.")
        super().__init__(value)

    def __eq__(self, other):
        if isinstance(other, Phone):
            return self.value == other.value
        if isinstance(other, str):
            return self.value == other
        return False


class Record:
    """Запис контакту: ім’я + телефони"""
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        """Додати телефон"""
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        """Видалити телефон"""
        for p in self.phones:
            if p == phone:
                self.phones.remove(p)
                return True
        return False

    def edit_phone(self, old_phone, new_phone):
        """Редагувати існуючий телефон"""
        for p in self.phones:
            if p == old_phone:
                p.value = Phone(new_phone).value
                return True
        return False

    def find_phone(self, phone):
        """Пошук телефону в записі"""
        for p in self.phones:
            if p == phone:
                return p
        return None

    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    """Книга контактів"""
    def add_record(self, record):
        """Додати запис у книгу"""
        self.data[record.name.value] = record

    def find(self, name):
        """Знайти запис за ім’ям"""
        return self.data.get(name)

    def delete(self, name):
        """Видалити запис за ім’ям"""
        return self.data.pop(name, None) is not None


#-- перевірка згідно тз 
if __name__ == "__main__":
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону у записі John
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

    # Видалення запису Jane
    book.delete("Jane")
