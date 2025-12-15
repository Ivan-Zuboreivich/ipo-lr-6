import random
positive = 0
lp = []
negative = 0
ln = []
zero = 0
lz = []
list = [random.randint(-50, 50) for i in range(0,25) if i<25]
for i in list:
    if i < 0:
        negative += 1
        ln.append(i)
    if i > 0:
        positive += 1
        lp.append(i)
    if i == 0:
        zero += 1
        lz.append(i)
print("Количество отрицательных элементов: ", negative, "Процент от всех элементов: ", negative/25*100,)
print("Отрицательные элементы: ", ln)
print("Количество положительных элементов: ", positive, "Процент от всех элементов: ", positive/25*100,)
print("Отрицательные элементы: ", lp)
print("Количество элементов, равных нулю:  ", zero, "Процент от всех элементов: ", zero/25*100,)
print("Отрицательные элементы: ", lz)

