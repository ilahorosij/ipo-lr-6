""" Вариант 4 Каленик Илья"""
import random
numbers = []#создаю список из рандомных чисел
for i in range(25):
    num = random.randint(-50,50)
    numbers.append(num)
print(numbers)
total = len(numbers)
#создаю списки, и проверяю на условие рандомне числа,куда относятся туда и добавляю и вывожу
zero =[]
positive = []
negative =[]
for i in range(25):
    if numbers[i] == 0:
        zero.append(numbers[i])
    if numbers[i] > 0:
        positive.append(numbers[i])
    if numbers[i] < 0:
        negative.append(numbers[i])
print(f"Нули: {len(zero)} элементов ({len(zero)/total*100:.1f}%)  числа: {zero}")
print(f"Положительные: {len(positive)} элементов ({len(positive)/total*100:.1f}%) числа: {positive}")
print(f"Отрицательные: {len(negative)} элементов ({len(negative)/total*100:.1f}%) числа: {negative}")