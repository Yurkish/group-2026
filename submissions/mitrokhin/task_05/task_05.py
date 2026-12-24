def check_password(password: str) -> list[str]:
    if not isinstance(password, str):
        raise TypeError

    has_digit = False
    has_upper = False
    has_lower = False
    for char in password:
        if char.isdigit():
            has_digit = True
        if char.isupper():
            has_upper = True
        if char.islower():
            has_lower = True

    errors = []
    if len(password) < 8:
        errors.append("too_short")
    if not has_digit:
        errors.append("no_digit")
    if not has_upper:
        errors.append("no_upper")
    if not has_lower:
        errors.append("no_lower")
    return errors
