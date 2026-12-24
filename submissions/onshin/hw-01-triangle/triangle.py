def classify_triangle(a, b, c):
    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (c + b <= a) or (c + a <= b):
        return "не треугольник"
    if a == b == c:
        return "равносторонний"
    if a == b or b == c or c == a:
        return 'равнобедренный'
    else:
        return 'разносторонний'
    