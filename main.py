from banner import show_banner
from colors import show_colors
from rich_table import show_table
from quote import get_quote
from qr_code import make_qr
from image_card import make_image
from date_parser import parse_date
from human_readable import humanize_number
from cow_message import cow_message
from emoji_text import show_emoji
from random_number import random_number
from current_date import current_date
from circle_calc import circle_calc
from save_note import save_note
from list_files import list_files

def main():
    show_banner()
    actions = {
        "1": ("Кольоровий текст", show_colors),
        "2": ("Таблиця бібліотек", show_table),
        "3": ("Отримати випадкову цитату з інтернету", get_quote),
        "4": ("Створити QR-код", make_qr),
        "5": ("Створити картинку з текстом", make_image),
        "6": ("Розібрати дату", parse_date),
        "7": ("Зручний формат числа", humanize_number),
        "8": ("Повідомлення від корови", cow_message),
        "9": ("Емодзі", show_emoji),
        "10": ("Випадкове число", random_number),
        "11": ("Поточна дата", current_date),
        "12": ("Площа та довжина кола", circle_calc),
        "13": ("Зберегти нотатку", save_note),
        "14": ("Показати файли папки", list_files),
        "0": ("Вихід", None)
    }

    while True:
        print("\n========== ГОЛОВНЕ МЕНЮ ==========")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        choice = input("Оберіть дію: ").strip()

        if choice == "0":
            print("До побачення!")
            break
        action = actions.get(choice)
        if action:
            try:
                action[1]()
            except Exception as error:
                print(f"Сталася помилка: {error}")
        else:
            print("Невірний пункт меню.")

if __name__ == "__main__":
    main()
