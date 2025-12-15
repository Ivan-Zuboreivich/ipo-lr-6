import random
n = random.randint(4,8)
m = random.randint(4,8)
index = random.randint(0,8)
keys = [-15, -4, -2, -7, 0, 3, 5, 12, 7]
matrix = []
summ = 0
for i in range(0,n):
    matrix.append([])
    for j in range(0,m):
        index = random.randint(0, 8)
        matrix[i].append(keys[index])
        if(keys[index] % 2 == 1):
            summ += keys[index]
for i in range(0,n):
    print(matrix[i])
print("сумма нечетных элементов", summ)