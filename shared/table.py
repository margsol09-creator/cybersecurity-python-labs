"""Утиліта для виводу даних у вигляді текстової таблиці."""


def print_table(headers: list[str], rows: list[list]) -> None:
    """Вивести таблицю з рамкою, підлаштовуючи ширину під дані."""
    cells = [[str(value) for value in row] for row in rows]
    widths = [len(header) for header in headers]
    for row in cells:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(value))

    border = "+" + "+".join("-" * (width + 2) for width in widths) + "+"

    def format_row(values: list[str]) -> str:
        pairs = zip(values, widths, strict=True)
        parts = (f" {value:<{width}} " for value, width in pairs)
        return "|" + "|".join(parts) + "|"

    print(border)
    print(format_row(headers))
    print(border.replace("-", "="))
    for row in cells:
        print(format_row(row))
    print(border)
