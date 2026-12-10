"""Практична робота 5. Задача 4. Таблиця цін.

Правила: student.md, розділ «Опис задач», задача 4.
Відкриті тести: pytest -k T04
Попередній перегляд у браузері: python preview.py НОМЕР_ВАРІАНТА
"""

from html import escape


def _format_price(value: float | int) -> str:
    num = float(value)
    if num.is_integer():
        return str(int(num))
    return f"{num:.2f}".replace(".", ",")


def build_price_table(site: dict) -> str:
    """Повертає фрагмент HTML: <table> для сайту, описаного словником site."""
    if not isinstance(site, dict):
        raise ValueError("Немає позицій")

    items = site.get("items")
    if not items:
        raise ValueError("Немає позицій")

    title = escape(str(site.get("title", "")))
    rows_html = []

    for item in items:
        name = item.get("name", "")
        note = item.get("note", "")
        price = item.get("price")

        if (
            isinstance(price, bool)
            or not isinstance(price, (int, float))
            or price < 0
        ):
            raise ValueError(f"Некоректна ціна: {name}")

        rows_html.append(
            "<tr>"
            f"<td>{escape(str(name))}</td>"
            f"<td>{escape(str(note))}</td>"
            f'<td class="num">{_format_price(price)}</td>'
            "</tr>"
        )

    avg = round(sum(float(item["price"]) for item in items) / len(items), 2)
    avg_text = _format_price(avg)

    table_html = (
        '<table class="price-table">'
        f"<caption>Ціни: {title}</caption>"
        "<thead><tr>"
        "<th>Назва</th>"
        "<th>Примітка</th>"
        "<th>Ціна, грн</th>"
        "</tr></thead>"
        f"<tbody>{''.join(rows_html)}</tbody>"
        "</table>"
    )
    avg_html = f'<p class="average">Середня ціна: {avg_text} грн</p>'
    return table_html + avg_html