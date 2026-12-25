rus = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
eng = "abcdefghijklmnopqrstuvwxyz"
symbols = "1234567890-=+!№;%?*()<>/|[]{}:'@#$^&, ."
alfs = [rus, rus.upper(), eng, eng.upper(), symbols]
def one_round(message, key, encrypt):
    result = ""
    counter = 0 
    for char in message:
        alf = next((a for a in alfs if char in a), None)
        if alf is None:
            result += char
            continue
        char_position = alf.index(char)
        key_number = int(key[counter % len(key)])
        if encrypt:
            new_position = (char_position + key_number) % len(alf)
        else:
            new_position = (char_position - key_number) % len(alf)
        result += alf[new_position]
        counter += 1
    return result
def encrypt(message, key1, key2, key3):
    message = one_round(message, key1, True)
    message = one_round(message, key2, True)
    message = one_round(message, key3, True)
    return message
def decrypt(message, key1, key2, key3):
    message = one_round(message, key2, False)
    message = one_round(message, key1, False)
    message = one_round(message, key3, False)
    return message
def valid_key(key):
    return key != "" and all(ch in "123456789" for ch in key)
while True:
    print("Многоалфавитное шифрование")
    text = input("\nВведите текст (exit - выход): ")
    if text.lower() == "exit":
        print("Программа завершена")
        break
    while True:
        action = input("\n1 - Шифрование" + "\n2 - Дешифрование" + "\nВыберите действие: ")
        if action == "1" or action == "2":
            break
        print("Введите 1 или 2.")
    while True:
        key1 = input("\nВведите ключ первого контура: ")
        if valid_key(key1):
            break
        print("Ключ должен состоять только из цифр от 1 до 9.")
    while True:
        key2 = input("Введите ключ второго контура: ")
        if valid_key(key2):
            break
    while True:
        key3 = input("Введите ключ треьего контура: ")
        if valid_key(key3):
            break
        print("Ключ должен состоять только из цифр от 1 до 9.")
    if action == "1":
        print("\nЗашифрованный текст:", encrypt(text, key1, key2, key3))
    else:
        print("\nРасшифрованный текст:", decrypt(text, key1, key2, key3))
    answer = input("\nПродолжить? (y/n): ").lower()
    if answer != "y":
        print("Программа завершена")
        break