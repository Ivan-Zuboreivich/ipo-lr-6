import json
search = input("Что будем искать?")
with open("text.txt", "r", encoding="utf-8") as file:
    data = file.read()
c = data.count(search)
r = data.find(search)
for i in range(0,c):
    for j in data:
        pass


print(c)
print(r)
