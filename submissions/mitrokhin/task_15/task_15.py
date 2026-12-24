def flatten(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError

    result = []
    for item in items:
        if isinstance(item, list):
            part = flatten(item)
            result.extend(part)
        else:
            result.append(item)
    return result
