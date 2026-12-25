eng = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
rus = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
sym = "1234567890-=+!№;%:?*()<>/|[]{}:'@#$^&, ."
alf = eng + rus + sym

def caesar(text, shift):
    result = []
    for symbols in text: 
        position = alf.find(symbols)
        if position == -1:
            result.append(symbols)
            continue
        position = (position + shift) % len(alf)
        result.append(alf[position])
    return "".join(result)

while True:
    text = input("\nВведите текст: (exit - для выхода) ")
    if text.lower() == "exit":
        print("Программа завершена")
        break
    action = input("\nВыберите действие" + "\n1 - шифрование" + "\n2 - дешифрование " + "\nВаш выбор: ")
    while action not in ["1", "2"]:
        action = input("\nНеверный ввод. Пожалуйста, выберите 1 или 2: ")
    while True:
        value = input("\nВведите шаг сдвига: ")
        if value.isdecimal():
            shift = int(value)
            break
        print("\nШаг должен быть целым неотрицательным числом")
    if action == "2":
        shift *= -1
    result = caesar(text, shift)
    print("\nРезультат: " + result)
    answer = input("\nХотите продолжить? (y/n): ").lower()
    if answer != "y":
        print("Программа завершена")
        break