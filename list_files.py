import os

def list_files():
    print("Файли в поточній папці:")
    for name in os.listdir("."):
        if os.path.isfile(name):
            print("-", name)
