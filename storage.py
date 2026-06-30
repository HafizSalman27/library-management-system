import json
import os

def load_data(filename: str) -> list:
    """
    Read data from a JSON file and return it as a list.
    If the file does not exist, create it with an empty list.
    """
    if not os.path.exists(filename):
        save_data(filename, [])
    with open(filename, "r") as f:
        return json.load(f)


def save_data(filename: str, data: list) -> None:
    """
    Write a list of data into a JSON file.
    """
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)