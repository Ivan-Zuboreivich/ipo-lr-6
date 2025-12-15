number=int(input("Введите количество строк"))
list = []
sum = 0
if (type(number) == int):
    for i in range(0, number):
        list.append(input("Введите строку"))
    for i in list:
        sum += i.count(" ") + 1
print(sum)