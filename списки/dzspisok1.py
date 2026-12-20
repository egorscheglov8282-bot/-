# Попытка 1: основной список
spisok = ["хлеб", "молоко", "яйца"]
spisok.append("сыр")# добавляем в конец
spisok.insert(0, "вода")# вставляем в начало
spisok.remove("молоко")# удаляем по значению
print("Попытка 1 — итоговый список:", spisok)
print("Попытка 1 — длина:", len(spisok))
# Попытка 2: список из одного элемента
spisok2 = ["молоко"]
spisok2.append("сыр")
spisok2.insert(0, "вода")
spisok2.remove("молоко")
print("Попытка 2 — итоговый список:", spisok2)
print("Попытка 2 — длина:", len(spisok2))
