import cowsay

def cow_message():
    message = input("Введіть повідомлення: ").strip()
    cowsay.cow(message if message else "Привіт, студенте!")
