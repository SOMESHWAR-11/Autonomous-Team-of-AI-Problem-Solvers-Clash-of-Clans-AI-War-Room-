
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "game"

EXPECTED_TROOPS = {
    "barbarian",
    "archer",
    "giant",
    "goblin",
    "wall_breaker",
    "balloon",
    "wizard"
}

EXPECTED_TOWN_HALLS = {1, 2, 3, 4, 5}


def load_json(filename):
    path = DATA_DIR / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing file: {filename}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validate_troops():
    database = load_json("troops.json")
    records = database.get("records", [])

    troop_map = {
        troop["id"]: troop
        for troop in records
    }

    missing = EXPECTED_TROOPS - set(troop_map)

    if missing:
        raise ValueError(f"Missing troops: {sorted(missing)}")

    for troop_id in sorted(EXPECTED_TROOPS):
        troop = troop_map[troop_id]

        required = [
            "unlock_town_hall",
            "barracks_level_required",
            "housing_space",
            "movement_speed",
            "max_level_by_town_hall",
            "levels",
            "source_urls"
        ]

        for field in required:
            if field not in troop:
                raise ValueError(
                    f"{troop_id}: missing {field}"
                )

        if not troop["source_urls"]:
            raise ValueError(
                f"{troop_id}: source URL missing"
            )

        if not troop["levels"]:
            raise ValueError(
                f"{troop_id}: level statistics missing"
            )

        for level in troop["levels"]:
            for field in [
                "level",
                "hitpoints",
                "damage_per_second"
            ]:
                if field not in level:
                    raise ValueError(
                        f"{troop_id}: level missing {field}"
                    )

            if level["hitpoints"] <= 0:
                raise ValueError(f"{troop_id}: invalid HP")

            if level["damage_per_second"] < 0:
                raise ValueError(f"{troop_id}: invalid DPS")

        caps = troop["max_level_by_town_hall"]

        if set(caps.keys()) != {"1", "2", "3", "4", "5"}:
            raise ValueError(
                f"{troop_id}: TH1-TH5 cap mapping incomplete"
            )

        print(
            f"PASS: {troop['name']} "
            f"({len(troop['levels'])} level records)"
        )


def validate_spells():
    database = load_json("spells.json")
    records = database.get("records", [])

    if not records:
        raise ValueError("No spell records found")

    for spell in records:
        if not spell.get("source_urls"):
            raise ValueError(
                f"{spell['id']}: source URL missing"
            )

        for field in [
            "unlock_town_hall",
            "housing_space",
            "radius_tiles",
            "effect",
            "levels"
        ]:
            if field not in spell:
                raise ValueError(
                    f"{spell['id']}: missing {field}"
                )

        print(f"PASS: {spell['name']}")


def validate_town_halls():
    database = load_json("town_halls.json")
    records = database.get("records", [])

    levels = {
        record["town_hall_level"]
        for record in records
    }

    if levels != EXPECTED_TOWN_HALLS:
        raise ValueError(
            "Town Hall progression must contain TH1-TH5"
        )

    for record in records:
        if "available_troops" not in record:
            raise ValueError(
                f"TH{record['town_hall_level']}: troop list missing"
            )

        print(
            f"PASS: Town Hall {record['town_hall_level']}"
        )


def main():
    print("PHASE 2 DATABASE VALIDATION")
    print("=" * 45)

    validate_troops()
    validate_spells()
    validate_town_halls()

    print("=" * 45)
    print("STRUCTURAL VALIDATION PASSED")
    print("Source URLs are recorded for review.")
    print("In-game verification is still required.")


if __name__ == "__main__":
    main()
