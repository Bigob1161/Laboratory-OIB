rus = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
eng = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
alf = rus + rus.lower() + eng + eng.lower() + " 0123456789.,!?-:;()\"'@#$%^&*+=/\\|<>{}[]№"
def vigenere(text, key, action):
    result = ""
    key_index = 0
    for char in text:
        if char in alf:
            key_char = key[key_index % len(key)]
            shift = alf.index(key_char)
            position = alf.index(char)
            if action == "1":
                new_position = (position + shift) % len(alf)
            else:
                new_position = (position - shift) % len(alf)
            result += alf[new_position]
            key_index += 1
        else:
            result += char
    return result
def key_is_correct(key):
    if key == "":return False
    for char in key:
        if char not in alf:
            return False
    return True
while True:
    text = input("\nВведите сообщение (exit - выход): ")
    if text.lower() == "exit":
        break
    action = input("1 - Шифрование\n2 - Дешифрование\nВаш выбор: ")
    while action != "1" and action != "2":
        action = input("Введите 1 или 2: ")
    key = input("Введите ключ: ")
    while not key_is_correct(key):
        key = input("Ключ не должен быть пустым и состоять из символов алфавита: ")
    print("Результат:", vigenere(text, key, action))
    answer = input("Продолжить? (y/n): ")
    if answer.lower() != "y":
        break