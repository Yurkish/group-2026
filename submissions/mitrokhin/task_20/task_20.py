# Сортировка вставками. Среднее и худшее время O(n^2).
def insertion_sort(nums: list[int]) -> list[int]:
    result = []
    for number in nums:
        position = len(result)
        while position > 0 and result[position - 1] > number:
            position -= 1
        result.insert(position, number)
    return result
