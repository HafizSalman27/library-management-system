import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent


def _resolve_path(filename: str) -> Path:
    path = Path(filename)
    return path if path.is_absolute() else BASE_DIR / path


def load_data(filename: str) -> list[dict[str, Any]]:
    """Read data from a JSON file and return it as a list."""
    path = _resolve_path(filename)
    if not path.exists():
        save_data(filename, [])
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_data(filename: str, data: list[dict[str, Any]]) -> None:
    """Write a list of data into a JSON file."""
    path = _resolve_path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)