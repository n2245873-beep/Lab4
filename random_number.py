import random

def random_number():
    try:
        start = int(input("Від: "))
        end = int(input("До: "))
        if start > end:
            print("Перше число має бути меншим або рівним другому.")
            return
        print("Випадкове число:", random.randint(start, end))
    except ValueError:
        print("Введіть цілі числа.")
