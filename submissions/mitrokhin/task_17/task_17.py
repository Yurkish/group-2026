import csv
import json
from pathlib import Path


def csv_to_json(csv_path: str | Path, json_path: str | Path) -> list[dict]:
    students = []
    with open(csv_path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            row["age"] = int(row["age"])
            row["grade"] = int(row["grade"])
            students.append(row)

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=2)
    return students
