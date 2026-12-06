"""Завдання 2: багаторівнева система контролю доступу (варіант 15)."""

import os
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
)

from shared.student import STUDENT_NAME, VARIANT_NUMBER
from shared.table import print_table

USERS = {
    "quantum_researcher": {
        "role": "quantum_security",
        "clearance": 4,
        "department": "Quantum Research",
        "active": True,
    },
    "post_quantum_dev": {
        "role": "pq_cryptographer",
        "clearance": 4,
        "department": "Post-Quantum",
        "active": True,
    },
    "network_security": {
        "role": "network_security",
        "clearance": 3,
        "department": "Network Security",
        "active": True,
    },
    "crypto_intern": {
        "role": "crypto_intern",
        "clearance": 1,
        "department": "Internship",
        "active": True,
    },
    "quantum_sim": {
        "role": "simulator",
        "clearance": 2,
        "department": "Simulation",
        "active": False,
    },
}
RESOURCES = [
    ("quantum_algorithms", 4),
    ("pq_implementations", 4),
    ("network_protocols", 3),
    ("learning_materials", 1),
    ("quantum_keys", 4),
    ("educational_content", 1),
    ("hybrid_systems", 3),
    ("quantum_computers", 4),
    ("crypto_libraries", 2),
    ("tutorials", 1),
]
SECURITY_LEVELS = (
    "Educational",
    "Research",
    "Classified Research",
    "Quantum Secure",
)
BLOCKED_USERS = {"quantum_sim", "quantum_attack", "algorithm_theft"}

# Додатковий логін, якого немає в системі, для перевірки "User not found".
UNKNOWN_USER = "quantum_attack"


def level_name(level: int) -> str:
    """Перетворити числовий рівень (1-4) на текстову назву."""
    return SECURITY_LEVELS[level - 1]


def check_access(username: str, resource_level: int) -> tuple[bool, str]:
    """Перевірити доступ користувача до ресурсу заданого рівня."""
    user = USERS.get(username)
    if user is None:
        return False, "User not found"
    if username in BLOCKED_USERS:
        return False, "User is blocked"
    if not user["active"]:
        return False, "Account inactive"
    if user["clearance"] >= resource_level:
        return True, ""
    return False, "Insufficient clearance"


def main() -> None:
    """Вивести ресурси та результати перевірки доступу."""
    print("=" * 79)
    print(
        f"Завдання 2. Контроль доступу | {STUDENT_NAME}, "
        f"варіант {VARIANT_NUMBER}"
    )
    print("=" * 79)

    print("Ресурси системи:")
    rows = [
        [number, name, level, level_name(level)]
        for number, (name, level) in enumerate(RESOURCES, start=1)
    ]
    print_table(["№", "Ресурс", "Рівень", "Гриф"], rows)

    print("\nКористувачі:")
    user_rows = [
        [
            name,
            data["role"],
            data["clearance"],
            data["department"],
            data["active"],
        ]
        for name, data in USERS.items()
    ]
    print_table(["Логін", "Роль", "Допуск", "Відділ", "Активний"], user_rows)

    print("\nРезультати перевірки доступу:")
    stats = {"ALLOW": 0, "DENY": 0}
    for username in [*USERS, UNKNOWN_USER]:
        for resource, level in RESOURCES:
            allowed, reason = check_access(username, level)
            if allowed:
                result = "ALLOW"
            else:
                result = f"DENY ({reason})"
            stats[result.split()[0]] += 1
            print(f"user={username} resource={resource} -> {result}")
    print(f"\nВсього: ALLOW - {stats['ALLOW']}, DENY - {stats['DENY']}")


if __name__ == "__main__":
    main()
