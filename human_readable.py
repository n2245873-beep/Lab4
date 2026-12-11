import humanize

def humanize_number():
    value = input("Введіть ціле число: ")
    try:
        number = int(value)
        print("Зручний запис:", humanize.intword(number))
        print("З розділенням тисяч:", humanize.intcomma(number))
    except ValueError:
        print("Потрібно ввести ціле число.")
