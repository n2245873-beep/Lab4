from rich.console import Console
from rich.table import Table

def show_table():
    table = Table(title="Бібліотеки проєкту")
    table.add_column("Тип", style="cyan")
    table.add_column("Приклади", style="green")
    table.add_row("Зовнішні", "requests, rich, colorama, qrcode...")
    table.add_row("Вбудовані", "random, datetime, math, json, os")
    Console().print(table)
