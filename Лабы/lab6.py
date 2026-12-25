def get_order(key):
    order = []
    for letter in sorted(key):
        for j in range(len(key)):
            if key[j] == letter and j not in order:
                order.append(j)
                break
    return order
def make_table(length, n, skips):
    table = []
    count = 0
    i = 0
    while count < length:
        row = []
        for j in range(n):
            if [i, j] in skips:
                row.append(None)
            elif count < length:
                row.append('*')
                count += 1
            else:
                row.append('')
        table.append(row)
        i += 1
    return table
def encrypt(text, key, skips):
    table = make_table(len(text), len(key), skips)
    k = 0
    for i in range(len(table)):
        for j in range(len(key)):
            if table[i][j] == '*':
                table[i][j] = text[k]
                k += 1
    result = ''
    for j in get_order(key):
        for i in range(len(table)):
            if table[i][j] is not None and table[i][j] != '':
                result += table[i][j]
    return result
def decrypt(cipher, key, skips):
    table = make_table(len(cipher), len(key), skips) 
    k = 0
    for j in get_order(key):
        for i in range(len(table)):
            if table[i][j] == '*':
                table[i][j] = cipher[k]
                k += 1
    result = ''
    for i in range(len(table)):
        for j in range(len(key)):
            if table[i][j] is not None and table[i][j] != '':
                result += table[i][j]
    return result
while True:
    choice = input('\n1 - Зашифровать, 2 - Расшифровать, 0 - Выход: ')
    if choice != '1' and choice != '2':
        break
    text = input('Текст: ')
    key = input('Ключевое слово: ').upper() 
    skips = []
    for pair in input('Пропуски: ').split():
        r, c = pair.split(',')
        skips.append([int(r) - 1, int(c) - 1])
    if choice == '1':
        print('Криптограмма:', encrypt(text, key, skips))
    else:
        print('Текст:', decrypt(text, key, skips))