from pathlib import Path


def folder_size(path: str | Path) -> tuple[int, int]:
    count = 0
    size = 0
    folder = Path(path)
    for entry in folder.iterdir():
        if not entry.is_symlink() and entry.is_file():
            count += 1
            size += entry.stat().st_size
    return count, size
