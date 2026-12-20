scores = {"Аня": 85, "Борис": 54, "Вера": 91}#словарь
for name , score in scores.items():#перебираем пары с помощью .items
    if score >= 60:#больше 60 условие
        print(f"{name} : {score}")# вывод имени и счета
