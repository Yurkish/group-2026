def roman_list(text: str) -> list[int]:
    if not isinstance(text, str):
        raise TypeError

    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    result = []
    number = 0
    previous = 0
    for char in text + "!":
        if char == "!":
            if previous != 0:
                result.append(number + previous)
            number = 0
            previous = 0
            continue

        if char not in values:
            raise ValueError
        current = values[char]
        # В IV единицу вычитаем, а в VI пятёрку прибавляем.
        if previous < current:
            number -= previous
        else:
            number += previous
        previous = current

    return result
