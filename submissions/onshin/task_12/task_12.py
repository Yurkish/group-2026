def analyze_clubs(first: list[str], second: list[str],
                  roster: list[str]) -> dict[str, set[str]]:
    a = set(first)
    b = set(second)
    students = set(roster)
    members = a | b
    return {
        "any": members,
        "both": a & b,
        "only_first": a - b,
        "none": students - members,
    }
