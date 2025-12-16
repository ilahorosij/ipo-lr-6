""" Вариант 4 Каленик Илья"""
import random

rows = random.randrange(4, 8)  # значения 4, 5, 6, 7
cols = random.randrange(4, 8)  # значения 4, 5, 6, 7

index = 0 
values = [-15, -4, -2, -7, 0, 3, 5, 12, 9] 
matrix = []

for i in range(rows):
    row = []
    for j in range(cols): 
        row.append(values[index % len(values)])
        index += 1
    matrix.append(row)#создал матрицу

for row in matrix:
    for element in row:

        print(f"{element:4}", end="")#вывожу матрицу
    print() 

sum= 0
for row in matrix:
    for element in row:
        if element % 3 !=0:#проверка деление на три
            sum +=element
print("сумма элементов не кратных трех", sum)