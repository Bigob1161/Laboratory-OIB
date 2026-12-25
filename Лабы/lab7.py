import random
def make_gamma(key, length):
    rnd = random.Random(key)
    gamma = []
    for i in range(length):
        gamma.append(rnd.randint(0, 255))
    return gamma

def xor_cipher(codes, gamma):
    result = []
    for i in range(len(codes)):
        result.append(codes[i] ^ gamma[i])
    return result

def input_key():
    while True:
        key = input("Введите ключ (целое число): ")
        if key.isdigit():
            return int(key)
        print("Ключ должен быть целым неотрицательным числом")

while True:
    print("\n1 - Зашифровать")
    print("2 - Расшифровать")
    print("3 - Выход")
    action = input("Ваш выбор: ")
    if action == "3":
        print("До свидания!")
        break
    if action != "1" and action != "2":
        print("Неверный выбор")
        continue
    if action == "1":
        text = input("Введите сообщение: ")
        key = input_key()
        codes = []
        for char in text:
            codes.append(ord(char))
        gamma = make_gamma(key, len(codes))
        result = xor_cipher(codes, gamma)
        print("Гамма:", *gamma)
        print("Криптограмма (коды):", *result)
        cipher = ""
        for code in result:
            if code < 32 or 127 <= code < 160:
                cipher += "·"
            else:
                cipher += chr(code)
        print("Криптограмма (символы):", cipher)
    else:
        line = input("Введите коды криптограммы через пробел: ").split()
        codes = []
        correct = True
        for x in line:
            if not x.isdigit():
                correct = False
                break
            codes.append(int(x))
        if not correct or len(codes) == 0:
            print("Коды должны быть целыми числами через пробел")
            continue
        key = input_key()
        gamma = make_gamma(key, len(codes))
        result = xor_cipher(codes, gamma)
        text = ""
        for code in result:
            text += chr(code)
        print("Расшифрованный текст:", text)