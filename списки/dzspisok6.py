spisok = [2, 5, 4, 8]#список
is_sorted = True#отсортирован
for i in range(len(spisok) - 1):# i в диапозоне 0 до len(spisok)-1
    if spisok[i] > spisok[i + 1]:#сравнение текущего элемента со следующим
        is_sorted = False#список не отсортирован
        break#стоп цикла
if is_sorted:
    print(f"Список {spisok}: отсортирован")
else:
    print(f"Список {spisok}: не отсортирован")
            
