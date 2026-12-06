"""Завдання 1: комплексний аналізатор надійності паролів (варіант 15)."""

import os
import random
import string
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
)

from shared.student import STUDENT_NAME, VARIANT_NUMBER
from shared.table import print_table

PASSWORDS = [
    "IoT@S3curity",
    "standard",
    "Blockchain@Pr0tect",
    "typical123",
    "AI@Cybersec",
    "normal",
    "Quantum@Crypt0",
    "general123",
    "Edge@S3curity",
    "common",
]
CRITERIA = {
    "min_length": 8,
    "require_digits": True,
    "require_upper": True,
    "require_special": True,
}
FORBIDDEN_PASSWORDS = {
    "standard",
    "typical123",
    "normal",
    "general123",
    "common",
    "guest",
}

DUPLICATES_COUNT = 3
VERY_STRONG_EXTRA_LENGTH = 4


def add_duplicates(passwords: list[str], count: int) -> list[str]:
    """Додати в кінець списку дублікати випадково обраних паролів."""
    indexes = [random.randrange(len(passwords)) for _ in range(count)]
    return passwords + [passwords[index] for index in indexes]


def check_groups(password: str) -> dict[str, bool]:
    """Визначити, які групи символів присутні в паролі."""
    return {
        "digit": any(char.isdigit() for char in password),
        "upper": any(char.isupper() for char in password),
        "lower": any(char.islower() for char in password),
        "special": any(char in string.punctuation for char in password),
    }


def evaluate_password(
    password: str,
    all_passwords: list[str],
    criteria: dict,
    forbidden: set[str],
) -> str:
    """Оцінити надійність пароля за алгоритмом із завдання."""
    min_length = criteria["min_length"]
    if password.lower() in forbidden or len(password) < min_length:
        return "Заборонений"

    groups = check_groups(password)
    required = []
    if criteria.get("require_digits"):
        required.append(groups["digit"])
    if criteria.get("require_upper"):
        required.append(groups["upper"])
    if criteria.get("require_special"):
        required.append(groups["special"])

    if all(required):
        is_long = len(password) >= min_length + VERY_STRONG_EXTRA_LENGTH
        is_unique = all_passwords.count(password) == 1
        if is_long and is_unique:
            return "Дуже сильний"
        return "Сильний"
    if any(required):
        return "Середній"
    return "Слабкий"


def describe(password: str, all_passwords: list[str]) -> list[str]:
    """Підготувати додаткові колонки таблиці для пароля."""
    groups = check_groups(password)
    marks = ["+" if groups[key] else "-" for key in groups]
    repeats = all_passwords.count(password)
    return [str(len(password)), *marks, str(repeats)]


def main() -> None:
    """Запустити аналіз паролів та вивести результат таблицею."""
    print("=" * 79)
    print(
        f"Завдання 1. Аналізатор паролів | {STUDENT_NAME}, "
        f"варіант {VARIANT_NUMBER}"
    )
    print("=" * 79)

    passwords = add_duplicates(PASSWORDS, DUPLICATES_COUNT)
    added = passwords[len(PASSWORDS) :]
    print(f"Додано дублікати паролів: {', '.join(added)}")
    print(f"Критерії: {CRITERIA}")

    rows = []
    for number, password in enumerate(passwords, start=1):
        level = evaluate_password(
            password, passwords, CRITERIA, FORBIDDEN_PASSWORDS
        )
        rows.append([number, password, *describe(password, passwords), level])

    headers = [
        "№",
        "Пароль",
        "Довж.",
        "Цифра",
        "ВЕЛ",
        "мал",
        "Спец",
        "Повт.",
        "Оцінка",
    ]
    print_table(headers, rows)

    summary: dict[str, int] = {}
    for row in rows:
        summary[row[-1]] = summary.get(row[-1], 0) + 1
    print("Підсумок:", ", ".join(f"{k} - {v}" for k, v in summary.items()))


if __name__ == "__main__":
    main()
