""" Вариант 4 Каленик Илья"""
# Просим ввести что искать
word = input("Что ищем? ")

# Открываем файл
file = open('b.txt', 'r', encoding='utf-8')
text = file.readlines()
file.close()

# Список для найденных строк
result = []

# Ищем строки где есть наше слово
for n, line in enumerate(text, 1):
    if word in line:
        clean_line = line.strip()  # Убираем лишние пробелы
        result.append((n, clean_line))

# Сортируем по длине строки (от коротких к длинным)
result.sort(key=lambda x: len(x[1]))

# Показываем что нашли
if result:
    print(f"Нашёл {len(result)} строк:")
    for number, text_line in result:
        print(f"Строка {number}: {text_line}")
else:
    print("Ничего не нашёл")