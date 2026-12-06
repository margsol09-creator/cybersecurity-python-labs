"""Лабораторна робота №1: запуск усіх завдань."""

import os
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
)

from labs.lab01 import task1, task2, task3
from shared.student import GROUP_NAME, STUDENT_NAME, VARIANT_NUMBER


def main() -> None:
    """Вивести дані студента та послідовно запустити три завдання."""
    print(f"Студент: {STUDENT_NAME}")
    print(f"Група:   {GROUP_NAME}")
    print(f"Варіант: {VARIANT_NUMBER}\n")
    task1.main()
    print()
    task2.main()
    print()
    task3.main()


if __name__ == "__main__":
    main()
