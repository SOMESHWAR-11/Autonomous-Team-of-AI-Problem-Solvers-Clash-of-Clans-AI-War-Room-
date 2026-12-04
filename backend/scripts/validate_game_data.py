from pathlib import Path
import json
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "game" / "buildings.json"

BACKUP = Path(__file__).with_name("validate_game_data.py.bak")

EXPECTED_COUNT = 21
TOWN_HALLS = ["1", "2", "3", "4", "5"]

errors = []

def error(message):
    errors.append(message)
    print("FAIL:", message)

def main():
    if not DATA_FILE.exists():
        print("FAIL: buildings.json not found")
        return 1

    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        print("FAIL: Invalid JSON:", exc)
        return 1

    records = data.get("records", [])

    print("COMPLETE BUILDING DATABASE VALIDATION")
    print("=" * 55)

    if len(records) != EXPECTED_COUNT:
        error(f"Expected {EXPECTED_COUNT} records, found {len(records)}")

    ids = [item.get("id") for item in records]

    if len(ids) != len(set(ids)):
        error("Duplicate building IDs found")

    for item in records:
        building_id = item.get("id", "UNKNOWN")
        name = item.get("name", building_id)
        category = item.get("category")

        try:
            if not item.get("source", {}).get("url"):
                error(f"{building_id}: Missing source URL")

            unlock = item.get("unlocked_at_town_hall")

            if not isinstance(unlock, int) or unlock not in range(1, 6):
                error(f"{building_id}: Invalid unlocked_at_town_hall")

            levels = item.get("levels", [])

            if not levels:
                error(f"{building_id}: No level records")
                continue

            level_numbers = [x.get("level") for x in levels]

            if level_numbers != list(range(1, len(levels) + 1)):
                error(f"{building_id}: Level numbers are missing or unordered")

            for level in levels:
                number = level.get("level")
                required_th = level.get("town_hall_required")

                if not isinstance(required_th, int) or required_th not in range(1, 6):
                    error(f"{building_id} L{number}: Invalid Town Hall requirement")
                    continue

                if isinstance(unlock, int) and required_th < unlock:
                    error(f"{building_id} L{number}: Upgrade requires TH below unlock TH")

                if category == "trap":
                    if "damage" not in level:
                        error(f"{building_id} L{number}: Missing damage")
                else:
                    hp = level.get("hitpoints")
                    if not isinstance(hp, (int, float)) or hp <= 0:
                        error(f"{building_id} L{number}: Missing or invalid hitpoints")

            expected_caps = {}

            for th in range(1, 6):
                available = [
                    level["level"]
                    for level in levels
                    if isinstance(level.get("town_hall_required"), int)
                    and level["town_hall_required"] <= th
                ]
                expected_caps[str(th)] = max(available) if available else None

            actual_caps = item.get("max_level_by_town_hall")

            if actual_caps != expected_caps:
                error(
                    f"{building_id}: Cap mapping mismatch. "
                    f"Expected {expected_caps}, found {actual_caps}"
                )

            if category == "defense":
                profile = item.get("combat_profile", {})
                required_fields = [
                    "range_tiles",
                    "damage_type",
                    "targets_ground",
                    "targets_air"
                ]

                for field in required_fields:
                    if profile.get(field) is None:
                        error(f"{building_id}: Missing combat_profile.{field}")

            print(f"CHECKED: {name} ({len(levels)} levels)")

        except Exception as exc:
            error(f"{building_id}: Unexpected validation error: {exc}")

    print("\n" + "=" * 55)

    if errors:
        print(f"VALIDATION FAILED: {len(errors)} issue(s)")
        return 1

    print(f"SUCCESS: All {len(records)} building records passed.")
    print("Level records, HP/damage, unlocks, caps and defensive profiles checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
