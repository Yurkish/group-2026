def classify_triangle(a, b, c):
    if (any(x <= 0 for x in [a, b, c])) or any(sum([a, b, c]) - x <= x for x in [a, b, c]):
        return "не треугольник"
    if a == b == c:
        return "равносторонний"
    if (a == b) or (b == c) or (c == a):
        return "равнобедренный"
    return "разносторонний"
assert classify_triangle(3, 4, 5) == "разносторонний"
assert classify_triangle(5, 5, 5) == "равносторонний"
assert classify_triangle(5, 5, 8) == "равнобедренный"
assert classify_triangle(1, 2, 3) == "не треугольник"   # 1 + 2 == 3, сумма не больше третьей
assert classify_triangle(0, 5, 5) == "не треугольник"
assert classify_triangle(-1, 5, 5) == "не треугольник"
