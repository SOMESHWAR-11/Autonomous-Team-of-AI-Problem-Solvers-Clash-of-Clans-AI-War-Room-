
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "game"

DEFENSIVE_BUILDINGS = [
    "cannon",
    "archer_tower",
    "mortar",
    "air_defense",
    "wizard_tower"
]


def load_json(filename):
    path = DATA_DIR / filename

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validate():
    print("Game Database Validation")
    print("-" * 40)

    buildings = load_json("buildings.json")
    records = buildings["records"]

    building_map = {
        item["id"]: item for item in records
    }

    for building_id in DEFENSIVE_BUILDINGS:
        if building_id not in building_map:
            raise ValueError(f"Missing building: {building_id}")

        building = building_map[building_id]

        if not building.get("levels"):
            raise ValueError(f"Missing levels: {building_id}")

        if not building.get("combat_profile"):
            raise ValueError(f"Missing combat profile: {building_id}")

        profile = building["combat_profile"]

        required_fields = [
            "range_tiles",
            "damage_type",
            "targets_ground",
            "targets_air"
        ]

        for field in required_fields:
            if field not in profile:
                raise ValueError(
                    f"{building_id} missing {field}"
                )

        print(
            f"PASS: {building['name']} "
            f"({len(building['levels'])} levels)"
        )

    print("-" * 40)
    print("All five defensive building records passed.")


if __name__ == "__main__":
    validate()
