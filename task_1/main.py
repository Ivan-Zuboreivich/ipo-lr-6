summ = 0
list = ["Таможня", "Берег", "Резерв", "Эпицентр", "Развязка", "Лаборатория"]
for i in list:
     string = i.lower()
     if "б" in string:
         summ += 1
print(summ)


