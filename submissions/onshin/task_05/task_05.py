def check_password(password: str) -> list[str]:
    if not isinstance(password, str):
        raise TypeError

    digit = False
    upper = False
    lower = False
    for char in password:
        if char.isdigit():
            digit = True
        if char.isupper():
            upper = True
        if char.islower():
            lower = True

    errors = []
    if len(password) < 8:
        errors.append("too_short")
    if not digit:
        errors.append("no_digit")
    if not upper:
        errors.append("no_upper")
    if not lower:
        errors.append("no_lower")
    return errors
