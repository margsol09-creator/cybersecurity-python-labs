# cybersecurity-python-labs

Лабораторні роботи з Python для кібербезпеки.

## Запуск

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python labs\lab01\main.py
```

## Перевірка стилю (PEP-8)

```powershell
ruff check .
ruff format --check .
```

## Лабораторна робота №1 (варіант 15)

- `task1.py` - аналізатор надійності паролів
- `task2.py` - багаторівнева система контролю доступу
- `task3.py` - хешування (sha1 + сіль `00015`), CSV-база, JSON-журнал
