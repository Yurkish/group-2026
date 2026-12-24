def bin_to_dec(bin_str: str) -> int:
    if not isinstance(bin_str, str):
        raise TypeError
    if bin_str == "":
        raise ValueError

    value = 0
    for char in bin_str:
        if char not in "01":
            raise ValueError
        bit = int(char)
        value = value * 2 + bit
    return value

print(bin_to_dec("10110"))