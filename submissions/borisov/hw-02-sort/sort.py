def sort_numbers(values):
    new = values[:]
    for _ in range(len(values)):
        flag = False
        for j in range(len(values) - 1):
            if new[j + 1] < new[j]:
                tmp = new[j]
                new[j] = new[j + 1]
                new[j + 1] = tmp
                flag = True
        if not flag:
            break
    return new
assert sort_numbers([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]
assert sort_numbers([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert sort_numbers([1, 2, 3]) == [1, 2, 3]
assert sort_numbers([]) == []
assert sort_numbers([7]) == [7]
assert sort_numbers([2, 2]) == [2, 2]
assert sort_numbers([-1, 0, -5]) == [-5, -1, 0]

original = [3, 1, 2]
result = sort_numbers(original)
assert result == [1, 2, 3]
assert original == [3, 1, 2]   # исходный список не изменился