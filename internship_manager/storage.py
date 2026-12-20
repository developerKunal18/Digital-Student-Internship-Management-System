import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_data(filename):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / filename

    if not path.exists():
        save_data(filename, [])
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, list):
            raise ValueError(f"{filename} must contain a JSON list.")

        return records

    except json.JSONDecodeError as error:
        raise ValueError(
            f"The file {filename} contains invalid JSON."
        ) from error


def save_data(filename, records):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / filename

    with path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)
