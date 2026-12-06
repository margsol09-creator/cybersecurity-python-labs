"""Завдання 3: хешування, CSV-база та JSON-логування (варіант 15).

Алгоритм хешування - sha1, мінімальна довжина пароля - 9 символів.
"""

import csv
import functools
import hashlib
import json
import os
import sys
from datetime import datetime

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
)

from shared.student import STUDENT_NAME, VARIANT_NUMBER
from shared.table import print_table

HASH_ALGORITHM = "sha1"
MIN_PASSWORD_LENGTH = 9

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
USERS_FILE = os.path.join(DATA_DIR, "users.csv")
LOG_FILE = os.path.join(DATA_DIR, "log.json")

# Персональна сіль: номер варіанту, доповнений зліва нулями до 5 символів.
PERSONAL_SALT = str(VARIANT_NUMBER).zfill(5)

users_to_register = (
    ("quantum_admin", "Qu@ntumKey15"),
    ("alice", "Al1ce#Secure"),
    ("bob", "B0b$trongPass"),
    ("charlie", "Ch@rlie2026"),
    ("diana", "D1ana!Crypto"),
    ("eve", "Ev3_Hacker!"),
    ("frank", "Fr@nkly123"),
    ("grace", "Gr4ce*Hopper"),
    ("heidi", "He1di&Vault"),
    ("ivan", "Iv@nKyiv15"),
)

users_db: list[list[str]] = []


class ValidationError(Exception):
    """Пароль не відповідає політиці безпеки."""


def generate_hash(password: str, salt: str = "00000") -> str:
    """Повернути hex-хеш від конкатенації пароля та солі."""
    if not password or not salt:
        raise ValueError("Пароль і сіль не можуть бути порожніми")
    if len(password) < MIN_PASSWORD_LENGTH:
        raise ValidationError(
            f"Пароль коротший за {MIN_PASSWORD_LENGTH} символів"
        )
    hasher = hashlib.new(HASH_ALGORITHM)
    hasher.update((password + salt).encode("utf-8"))
    return hasher.hexdigest()


def create_user(username: str, password: str) -> tuple[str, str]:
    """Створити запис користувача (логін, хеш пароля)."""
    return username, generate_hash(password, PERSONAL_SALT)


def create_users(users_list: tuple[tuple[str, str], ...]) -> int:
    """Зареєструвати користувачів і записати їх у CSV-файл."""
    records = []
    for username, password in users_list:
        try:
            records.append(create_user(username, password))
        except (ValidationError, ValueError) as error:
            print(f"[!] Користувача '{username}' пропущено: {error}")

    os.makedirs(DATA_DIR, exist_ok=True)
    with open(USERS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["login", "password_hash"])
        writer.writerows(records)
    return len(records)


def load_users() -> list[list[str]]:
    """Зчитати базу користувачів із CSV-файлу."""
    with open(USERS_FILE, newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)
        return [row for row in reader if row]


def write_log(entry: dict) -> None:
    """Додати запис у JSON-журнал подій."""
    events = []
    try:
        with open(LOG_FILE, encoding="utf-8") as file:
            events = json.load(file)
    except FileNotFoundError:
        pass
    except json.JSONDecodeError:
        print("[!] Журнал пошкоджено, буде створено новий")
    events.append(entry)
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(events, file, ensure_ascii=False, indent=2)


def log_event(func):
    """Декоратор: записати кожну спробу входу в log.json."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = "failure"
        try:
            if func(*args, **kwargs):
                result = "success"
                return True
            return False
        finally:
            username = args[0] if args else kwargs.get("username", "")
            # Пароль у журнал не потрапляє - лише маска.
            safe_args = [username, "***"][: len(args)]
            safe_kwargs = {
                key: "***" if key == "password" else value
                for key, value in kwargs.items()
            }
            entry = {
                "event": "login",
                "user": username,
                "result": result,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "args": safe_args,
                "kwargs": safe_kwargs,
            }
            try:
                write_log(entry)
            except (PermissionError, OSError) as error:
                print(f"[!] Не вдалося записати журнал: {error}")

    return wrapper


@log_event
def login(username: str, password: str) -> bool:
    """Перевірити логін і пароль користувача за базою users_db."""
    if not username or not password:
        raise ValueError("Логін і пароль не можуть бути порожніми")
    password_hash = generate_hash(password, PERSONAL_SALT)
    for login_name, stored_hash in users_db:
        if login_name == username:
            return stored_hash == password_hash
    return False


def try_login(username: str, password: str) -> None:
    """Виконати спробу входу з обробкою винятків і вивести результат."""
    shown = password if password else "<порожній>"
    try:
        ok = login(username, password)
        status = "УСПІХ" if ok else "ВІДМОВА"
        print(f"login({username!r}, {shown!r}) -> {status}")
    except ValidationError as error:
        print(f"login({username!r}, {shown!r}) -> ValidationError: {error}")
    except ValueError as error:
        print(f"login({username!r}, {shown!r}) -> ValueError: {error}")


def main() -> None:
    """Зареєструвати користувачів, вивести базу та перевірити вхід."""
    print("=" * 79)
    print(
        f"Завдання 3. Хешування та автентифікація | {STUDENT_NAME}, "
        f"варіант {VARIANT_NUMBER}"
    )
    print(
        f"Алгоритм: {HASH_ALGORITHM}, мін. довжина: {MIN_PASSWORD_LENGTH}, "
        f"сіль: {PERSONAL_SALT}"
    )
    print("=" * 79)

    print("Перевірка generate_hash:")
    for password, salt in (("", "00015"), ("short", "00015")):
        try:
            generate_hash(password, salt)
        except ValidationError as error:
            print(f"  generate_hash({password!r}) -> ValidationError: {error}")
        except ValueError as error:
            print(f"  generate_hash({password!r}) -> ValueError: {error}")

    try:
        count = create_users(users_to_register)
        print(f"\nЗареєстровано {count} користувачів у {USERS_FILE}")
        users_db.extend(load_users())
    except FileNotFoundError as error:
        print(f"[!] Файл не знайдено: {error}")
        return
    except PermissionError as error:
        print(f"[!] Немає прав доступу до файлу: {error}")
        return
    except OSError as error:
        print(f"[!] Помилка вводу-виводу: {error}")
        return

    print("\nБаза користувачів (users.csv):")
    rows = [[i, name, h] for i, (name, h) in enumerate(users_db, start=1)]
    print_table(["№", "Логін", f"Хеш ({HASH_ALGORITHM})"], rows)

    print("\nСпроби входу:")
    attempts = (
        ("alice", "Al1ce#Secure"),
        ("ivan", "Iv@nKyiv15"),
        ("alice", "WrongPass123"),
        ("mallory", "Mall0ry#2026"),
        ("bob", "short"),
        ("", "Al1ce#Secure"),
        ("eve", ""),
    )
    for username, password in attempts:
        try_login(username, password)

    print(f"\nЖурнал подій збережено у {LOG_FILE}")


if __name__ == "__main__":
    main()
