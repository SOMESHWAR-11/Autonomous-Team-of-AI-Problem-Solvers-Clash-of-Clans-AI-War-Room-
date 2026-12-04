
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "game"

FILES = {
    "buildings": "buildings.json",
    "troops": "troops.json",
    "spells": "spells.json",
    "town_halls": "town_halls.json",
    "metadata": "metadata.json"
}


def load_json(filename):
    path = DATA_DIR / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validate():
    print("Clash of Clans Game Database Validation")
    print("-" * 45)

    for category, filename in FILES.items():
        data = load_json(filename)

        if not isinstance(data, dict):
            raise ValueError(f"{filename} must contain a JSON object")

        if category == "metadata":
            required = ["dataset_name", "supported_town_halls", "primary_source"]
        elif category == "town_halls":
            required = ["category", "supported_levels", "records"]
        else:
            required = ["category", "village", "supported_town_halls", "records"]

        for field in required:
            if field not in data:
                raise ValueError(f"{filename} is missing field: {field}")

        if category not in ("metadata", "town_halls"):
            if not isinstance(data["records"], list):
                raise ValueError(f"{filename}: records must be a list")

        print(f"PASS: {filename}")

    print("-" * 45)
    print("All JSON files are structurally valid.")


if __name__ == "__main__":
    validate()
