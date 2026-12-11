from dateutil import parser

def parse_date():
    value = input("Введіть дату, наприклад 19 October 2026: ")
    try:
        result = parser.parse(value, dayfirst=True)
        print("Розпізнана дата:", result.strftime("%d.%m.%Y"))
    except (ValueError, OverflowError):
        print("Не вдалося розпізнати дату.")
