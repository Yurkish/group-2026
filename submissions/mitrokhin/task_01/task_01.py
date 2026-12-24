def bin_to_dec(bin_str: str) -> int:
    if not isinstance(bin_str, str):
        raise TypeError
    if bin_str == "":
        raise ValueError

    value = 0
    for bit in bin_str:
        if bit not in "01":
            raise ValueError
        digit = int(bit)
        value = value * 2 + digit
    return value
