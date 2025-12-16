""" Вариант 4 Каленик Илья"""
import random

# Создаем список из 20 подсписков по 4 случайных числа
random_list = []
for i in range(20):
    inner_list = []
    for j in range(4):
        num = random.randint(-10, 10)
        inner_list.append(num)
    random_list.append(inner_list)
print("рандомные числа ", random_list)

# Находим уникальные комбинации
unique = set()
for inner_list in random_list:
    sorted_tuple = tuple(sorted(inner_list))  # Сортируем и делаем кортеж
    unique.add(sorted_tuple)  # Множество само уберет дубликаты
    
print("уникальные комбинации ", unique)