import qrcode

def make_qr():
    text = input("Введіть текст або посилання для QR-коду: ").strip()
    if not text:
        print("Текст не може бути порожнім.")
        return
    image = qrcode.make(text)
    image.save("student_qr.png")
    print("QR-код збережено у файлі student_qr.png")
