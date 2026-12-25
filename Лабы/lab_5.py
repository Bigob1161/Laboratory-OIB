while True:
    print("\n1. Зашифровать")
    print("2. Расшифровать")
    print("3. Выход")
    vibor = input("Ваш выбор: ")
    if vibor == "3":
        print("До свидания!")
        break
    if vibor != "1" and vibor != "2":
        print("Неверный выбор")
        continue
    key = input("Введите ключ (например 31524): ")
    if not key.isdigit():
        print("Ключ должен состоять только из цифр")
        continue
    kluch = []
    for x in key:
        kluch.append(int(x))
    n = len(kluch)
    if sorted(kluch) != list(range(1, n + 1)):
        print("Ключ должен содержать цифры от 1 до", n, "без повторов")
        continue
    text = input("Введите сообщение: ")
    result = ""
    if vibor == "1":
        while len(text) % n != 0:
            text += "_"
        for nomer in range(1, n + 1):
            stolb = kluch.index(nomer)
            for i in range(0, len(text), n):
                result += text[i + stolb]
        print("Зашифрованный текст:", result)
    else:
        if len(text) % n != 0:
            print("Длина сообщения должна делиться на", n)
            continue
        spisok = [""] * len(text)
        pos = 0
        for nomer in range(1, n + 1):
            stolb = kluch.index(nomer)
            for i in range(0, len(text), n):
                spisok[i + stolb] = text[pos]
                pos += 1
        for x in spisok:
            result += x
        print("Расшифрованный текст:", result.rstrip("_"))