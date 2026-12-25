import re
import secrets

SBOX = [
    [12, 4, 6, 2, 10, 5, 11, 9, 14, 8, 13, 7, 0, 3, 15, 1],
    [6, 8, 2, 3, 9, 10, 5, 12, 1, 14, 4, 7, 11, 13, 0, 15],
    [11, 3, 5, 8, 2, 15, 10, 13, 14, 1, 7, 4, 12, 9, 6, 0],
    [12, 8, 2, 1, 13, 4, 15, 6, 7, 0, 10, 5, 3, 14, 9, 11],
    [7, 15, 5, 10, 8, 1, 6, 13, 0, 9, 3, 14, 11, 4, 2, 12],
    [5, 13, 15, 6, 9, 2, 12, 10, 11, 7, 8, 1, 4, 3, 14, 0],
    [8, 14, 2, 5, 6, 9, 1, 12, 15, 4, 11, 0, 13, 10, 3, 7],
    [1, 7, 14, 13, 0, 5, 8, 3, 4, 15, 10, 6, 9, 12, 11, 2],
]
MASK32 = 0xFFFFFFFF
key = None

def main():
    run = True
    while run:
        print("1 Сгенерировать ключ")
        print("2 Ввести ключ")
        print("3 Зашифровать сообщение")
        print("4 Расшифровать сообщение")
        print("5 Выход")
        try:
            choice = int(input("Ваш выбор: "))
        except ValueError:
            print("Ошибка! Введите число")
            continue
        if choice == 1:
            generate_key()
        elif choice == 2:
            input_key()
        elif choice == 3:
            encrypt_message()
        elif choice == 4:
            decrypt_message()
        elif choice == 5:
            run = False
            print("Программа завершена")
        else:
            print("Ошибка! Выберите пункт от 1 до 5")

def generate_key():
    global key
    key_bytes = secrets.token_bytes(32)
    key = expand_key(key_bytes)
    print("Ключ (256 бит):", key_bytes.hex())
    print_subkeys()

def input_key():
    global key
    line = input("Введите ключ (64 шестнадцатеричных символа): ").strip()
    if not re.fullmatch(r"[0-9a-fA-F]{64}", line):
        print("Ошибка! Ключ должен содержать 64 шестнадцатеричных символа")
        return
    key = expand_key(bytes.fromhex(line))
    print("Ключ принят")
    print_subkeys()

def expand_key(key_bytes):
    return [int.from_bytes(key_bytes[4 * i:4 * i + 4], "big") for i in range(8)]

def print_subkeys():
    for i in range(8):
        print(f"K{i + 1} = {key[i]:08x}")

def encrypt_message():
    if key is None:
        print("Ошибка! Сначала задайте ключ (пункт 1 или 2)")
        return
    message = input("Введите сообщение: ")
    data = pad(message.encode("utf-8"))
    result = bytearray()
    for i in range(0, len(data), 8):
        block = int.from_bytes(data[i:i + 8], "big")
        result += cycle32(block, True).to_bytes(8, "big")
    print("Открытый текст (hex):", data.hex())
    print("Криптограмма (hex):", result.hex())

def decrypt_message():
    if key is None:
        print("Ошибка! Сначала задайте ключ (пункт 1 или 2)")
        return
    line = input("Введите криптограмму (hex): ").strip()
    if not re.fullmatch(r"[0-9a-fA-F]+", line) or len(line) % 16 != 0:
        print("Ошибка! Длина криптограммы должна быть кратна 16 hex-символам")
        return
    data = bytes.fromhex(line)
    result = bytearray()
    for i in range(0, len(data), 8):
        block = int.from_bytes(data[i:i + 8], "big")
        result += cycle32(block, False).to_bytes(8, "big")
    try:
        plain = unpad(bytes(result))
        print("Расшифрованное сообщение:", plain.decode("utf-8"))
    except ValueError:
        print("Ошибка! Неверный ключ или повреждённая криптограмма")

def cycle32(block, encrypt):
    n1 = block & MASK32
    n2 = block >> 32
    for i in range(32):
        if encrypt:
            k = key[i % 8] if i < 24 else key[31 - i]
        else:
            k = key[i] if i < 8 else key[(31 - i) % 8]
        n1, n2 = n2 ^ f(n1, k), n1
    return (n1 << 32) | n2

def f(a, k):
    s = (a + k) & MASK32
    out = 0
    for j in range(8):
        nibble = (s >> (4 * j)) & 0xF
        out |= SBOX[j][nibble] << (4 * j)
    return ((out << 11) | (out >> 21)) & MASK32

def pad(data):
    pad_len = 8 - len(data) % 8
    return data + bytes([pad_len]) * pad_len

def unpad(data):
    pad_len = data[-1]
    if pad_len < 1 or pad_len > 8 or data[-pad_len:] != bytes([pad_len]) * pad_len:
        raise ValueError("неверное дополнение")
    return data[:-pad_len]
