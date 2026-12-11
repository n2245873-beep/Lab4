from PIL import Image, ImageDraw

def make_image():
    text = input("Введіть текст для картинки: ").strip()
    image = Image.new("RGB", (800, 300), "white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 790, 290), outline="navy", width=5)
    draw.text((35, 130), text if text else "Мій проєкт", fill="black")
    image.save("student_card.png")
    print("Картинку збережено у файлі student_card.png")
