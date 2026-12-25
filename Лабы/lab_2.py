eng = "ABCDEFGHIJKLMNOPQRSTUVWXYZАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
alf = eng + eng.lower() + "1234567890-=+!№;%?*()<>/|[]{}:'@#$^&, ."
while True:
    result = []
    text = input("\nВведите текст (exit - выход): ")
    if text.lower() == "exit":
        print("Программа завершена")
        break
    action = input("\nВыберите действие " + "\n1 - Шифровка" + "\n2 - Дешифровка\n")
    while action not in ["1", "2"]:
        action = input("Выберите либо 1 либо 2: ")
    while True:
        value = input("\nВведите ключ: ")
        if value.isdecimal():
            break
        print("\nВведите ключ который является неотрицательным числом")
    for i, symbols in enumerate(text):
        if symbols in alf:
            position = alf.index(symbols)
            shift = int(value[i % len(value)])
            if action == "1":
                next_position = (position + shift) % len(alf)
            else: next_position = (position - shift) % len(alf)
            result.append(alf[next_position])
        else: result.append(symbols)
    print("\nРЕЗУЛЬТАТ: " + "".join(result))
    answer = input("\nХотите продолжить программу (y/n): ").lower()
    if answer != "y": 
        print("Программа завершена ")
        break