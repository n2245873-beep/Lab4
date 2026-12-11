import json

def save_note():
    note = input("Введіть нотатку: ")
    try:
        with open("notes.json", "r", encoding="utf-8") as file:
            notes = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        notes = []
    notes.append(note)
    with open("notes.json", "w", encoding="utf-8") as file:
        json.dump(notes, file, ensure_ascii=False, indent=4)
    print("Нотатку збережено у notes.json")
