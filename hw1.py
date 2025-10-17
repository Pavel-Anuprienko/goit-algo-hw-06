from collections import UserDict
from typing import List, Optional


class Field:
    def __init__(self, value: str):
        self.value = value

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.value!r})"


class Name(Field):
    def __init__(self, value: str):
        if not isinstance(value, str):
            raise TypeError("Name must be a string.")
        name = value.strip()
        if not name:
            raise ValueError("Name cannot be empty.")
        super().__init__(name)


class Phone(Field):
    def __init__(self, value: str):
        if not isinstance(value, str):
            raise TypeError("Phone must be a string of digits.")
        digits = value.strip()
        if not digits.isdigit() or len(digits) != 10:
            raise ValueError("Phone must contain exactly 10 digits.")
        super().__init__(digits)


class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones: List[Phone] = []

    def add_phone(self, phone_str: str) -> None:
        phone = Phone(phone_str)
        self.phones.append(phone)

    def remove_phone(self, phone_str: str) -> None:
        for i, ph in enumerate(self.phones):
            if ph.value == phone_str:
                del self.phones[i]
                return
        raise ValueError(f"Phone '{phone_str}' not found for contact '{self.name.value}'.")

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        for i, ph in enumerate(self.phones):
            if ph.value == old_phone:
                new_ph = Phone(new_phone)
                self.phones[i] = new_ph
                return
        raise ValueError(f"Old phone '{old_phone}' not found for contact '{self.name.value}'.")

    def find_phone(self, phone_str: str) -> Optional[Phone]:
        for ph in self.phones:
            if ph.value == phone_str:
                return ph
        return None

    def __str__(self) -> str:
        phones_str = "; ".join(p.value for p in self.phones) if self.phones else "No phones"
        return f"Contact name: {self.name.value}, phones: {phones_str}"

    def __repr__(self) -> str:
        return f"Record(name={self.name!r}, phones={self.phones!r})"


class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        if not isinstance(record, Record):
            raise TypeError("add_record expects a Record instance.")
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        return self.data.get(name)

    def delete(self, name: str) -> bool:
        if name in self.data:
            del self.data[name]
            return True
        return False

    def __str__(self) -> str:
        if not self.data:
            return "<AddressBook: empty>"
        lines = []
        for name, record in self.data.items():
            lines.append(str(record))
        return "\n".join(lines)

    def __repr__(self) -> str:
        return f"AddressBook({self.data!r})"

if __name__ == "__main__":
    book = AddressBook()
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    book.add_record(john_record)
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)
    print("All contacts:")
    print(book)
    print("------")
    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")

    print("After edit John:")
    print(john)
    found_phone = john.find_phone("5555555555") if john else None
    print(f"{john.name.value}: {found_phone.value if found_phone else 'not found'}")
    deleted = book.delete("Jane")
    print(f"Jane deleted: {deleted}")
    print("Final address book:")
    print(book)
