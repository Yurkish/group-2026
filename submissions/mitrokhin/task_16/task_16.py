from pathlib import Path


def folder_size(path: str | Path) -> tuple[int, int]:
    folder = Path(path)
    count = 0
    size = 0
    for file in folder.iterdir():
        if file.is_file():
            count += 1
            size += file.stat().st_size
    return count, size
