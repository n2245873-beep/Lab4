import requests

def get_quote():
    try:
        response = requests.get("https://api.quotable.io/random", timeout=8)
        response.raise_for_status()
        data = response.json()
        print("\nЦитата:", data.get("content", "Текст не знайдено"))
        print("Автор:", data.get("author", "Невідомий"))
    except requests.RequestException:
        print("Не вдалося отримати цитату. Перевірте підключення до інтернету.")
