# Сортировка пузырьком
# Средняя сложность: O(n^2)
# Худшая сложность: O(n^2)

def sort_numbers(values):
    # создаю копию исходго списка
    result = values.copy()
    n = len(result)

    # перебираем числа в списке
    for i in range(n - 1):
        for j in range(n - 1 - i):
            # меняем числа местами
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]

    return result