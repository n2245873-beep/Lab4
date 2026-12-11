from colorama import init, Fore, Style

def show_colors():
    init(autoreset=True)
    print(Fore.GREEN + "Це зелений текст.")
    print(Fore.CYAN + "Це блакитний текст.")
    print(Style.BRIGHT + "Це яскравий текст.")
