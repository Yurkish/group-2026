# Сортировка вставками. Среднее и худшее время O(n^2).
def sort_numbers(values):
    result = []
    for number in values:
        position = len(result)
        while position > 0 and result[position - 1] > number:
            position -= 1
        result.insert(position, number)
    return result
