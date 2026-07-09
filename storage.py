import json
from pathlib import Path
from typing import Any

from constants import ADMINS_FILE, BOOKS_FILE, STUDENTS_FILE

BASE_DIR = Path(__file__).resolve().parent


def _resolve_path(filename: str) -> Path:
    path = Path(filename)
    return path if path.is_absolute() else BASE_DIR / path


def get_default_data_file(filename: str) -> str:
    """Return the normalized file name used by the app."""
    return {
        "admins.json": ADMINS_FILE,
        "books.json": BOOKS_FILE,
        "students.json": STUDENTS_FILE,
    }.get(filename, filename)


def load_data(filename: str) -> list[dict[str, Any]]:
    """Read data from a JSON file and return it as a list."""
    path = _resolve_path(get_default_data_file(filename))
    if not path.exists():
        save_data(filename, [])
        return []

    with path.open("r", encoding="utf-8") as file:
        content = file.read().strip()
        if not content:
            return []
        return json.loads(content)


def save_data(filename: str, data: list[dict[str, Any]]) -> None:
    """Write a list of data into a JSON file."""
    normalized_name = get_default_data_file(filename)
    path = _resolve_path(normalized_name)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
        file.write("\n")