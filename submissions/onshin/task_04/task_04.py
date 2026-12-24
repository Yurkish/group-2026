def clean_requirements(lines: list[str]) -> list[str]:
    versions = {}
    for line in lines:
        if not isinstance(line, str):
            raise TypeError
        parts = line.strip().split("==")
        if len(parts) != 2:
            continue

        name, version = parts
        if name == "" or not name.isascii():
            continue

        valid = True
        for char in name:
            if not char.isalnum() and char not in "_-":
                valid = False
                break
        for part in version.split("."):
            if not part.isascii() or not part.isdigit():
                valid = False
                break
        if valid:
            versions[name.lower()] = version

    result = []
    for name in sorted(versions):
        result.append(name + "==" + versions[name])
    return result
