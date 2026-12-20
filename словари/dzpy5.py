a = {"name": "Аня", "group": "ИВТ-21"}
print(a["name"])#выводит аня
print(a.get("age", "не указан"))#обработка отсутствующего ключа
print("group" in a)# in тут вывод true или false если нет в словаре