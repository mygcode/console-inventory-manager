"""Save and load the inventory as a JSON file."""

import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PATH = os.path.join(BASE_DIR, "inventory.json")


def load_inventory(path=DEFAULT_PATH):
    """Return the saved inventory, or an empty list if there is none."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Warning: the data file could not be read. Starting empty.")
        return []


def save_inventory(inventory, path=DEFAULT_PATH):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=2, ensure_ascii=False)
