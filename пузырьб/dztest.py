import random
from time import perf_counter


def make_data():
    random.seed(42)
    base = [random.randint(0, 9999) for _ in range(5000)]

    data = {
        "A_random": base,#случ набор
        "B_sorted": sorted(base),#отсорт
        "C_reverse": sorted(base, reverse=True),#обработ отсорт
        "D_nearly": None,#почти отсорт
        "E_dups": [random.randint(0, 49) for _ in range(5000)],
    }

    nearly = sorted(base)
    for _ in range(50):
        i = random.randint(0, len(nearly) - 2)
        nearly[i], nearly[i + 1] = nearly[i + 1], nearly[i]#смена сосед элемента
    data["D_nearly"] = nearly
    return data

# Обычн пузырь
def bubble_sort(a):
    result = a.copy()#копия
    srav = 0#счетчик срав
    swap = 0#счетчик обмен

    for i in range(len(result) - 1):
        for k in range(len(result) - 1 - i):
            srav += 1
            if result[k] > result[k + 1]:#сосед стоит неверно
                result[k], result[k + 1] = result[k + 1], result[k]#меняем их местами
                swap += 1

    return result, srav, swap

# пузырь с ранним выходом
def bubble_early(a):
    result = a.copy()#копия
    sravn = 0#счетчик срав
    swap = 0#счетчик обмен

    for i in range(len(result) - 1):
        changed = False#были ли обмены на этом проходе
        for k in range(len(result) - 1 - i):
            sravn += 1
            if result[k] > result[k + 1]:
                result[k], result[k + 1] = result[k + 1], result[k]
                swap += 1
                changed = True
        if not changed:#обменов не было => сортировка завершена
            break

    return result, sravn, swap

# пузырь с границей последнего обмена
def bubble_last_swap(a):
    result = a.copy()
    sravn = 0
    swap = 0
    right = len(result) - 1#граница неотсорт части

    while right > 0:
        last_swap = 0#позиция последнего обмена
        for k in range(right):
            sravn += 1
            if result[k] > result[k + 1]:
                result[k], result[k + 1] = result[k + 1], result[k]
                swap += 1
                last_swap = k
        right = last_swap

    return result, sravn, swap


def main():
    data = make_data()
    algorithms = [#алгоритмы
        ("Base", bubble_sort),
        ("Early exit", bubble_early),
        ("Last swap", bubble_last_swap),
    ]

    print("Проверка сортировки:")
    for name, values in data.items():
        expected = sorted(values)#эталон результат
        ok = all(function(values)[0] == expected for _, function in algorithms)#проверка дают ли алгоритмы один рез
        print(f"{name}: {'OK' if ok else 'ERROR'}")

    print("Результаты (время в миллисекундах):")
    print(f"{'Набор':<12} {'Версия':<12} {'Сравнения':>12} {'Обмены':>12} {'Время, мс':>12}")
    print("-" * 64)

    for name, values in data.items():
        for label, function in algorithms:
            start = perf_counter()#начало замера
            result, srav, swap = function(values)
            elapsed = (perf_counter() - start) * 1000#время в мс
            print(f"{name:<12} {label:<12} {srav:>12} {swap:>12} {elapsed:>12.2f}")

    print("число сравнений базовой версии:")
    print("n * (n - 1) / 2 = 5000 * 4999 / 2 = 12 497 500")


if __name__ == "__main__":
    main()
