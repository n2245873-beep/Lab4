import math

def circle_calc():
    try:
        radius = float(input("Введіть радіус кола: "))
        if radius < 0:
            print("Радіус не може бути від'ємним.")
            return
        print("Довжина кола:", round(2 * math.pi * radius, 2))
        print("Площа круга:", round(math.pi * radius ** 2, 2))
    except ValueError:
        print("Введіть число.")
