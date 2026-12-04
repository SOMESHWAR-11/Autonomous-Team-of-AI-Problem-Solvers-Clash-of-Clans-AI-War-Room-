
import json
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "game"
    / "buildings.json"
)

SOURCE = "https://cocwiki.com/buildings"

# HP values and TH requirements taken from the referenced
# community game-data tables. These are not official
# Supercell API records.

BUILDING_DATA = {
    "town_hall": {
        "source_url": f"{SOURCE}/town-hall",
        "levels": [
            {"level": 1, "town_hall_required": 1, "hitpoints": 400},
            {"level": 2, "town_hall_required": 2, "hitpoints": 800},
            {"level": 3, "town_hall_required": 3, "hitpoints": 1600},
            {"level": 4, "town_hall_required": 4, "hitpoints": 2000},
            {"level": 5, "town_hall_required": 5, "hitpoints": 2400}
        ],
        "max_level_by_town_hall": {
            "1": 1, "2": 2, "3": 3, "4": 4, "5": 5
        }
    },

    "gold_mine": {
        "source_url": f"{SOURCE}/gold-mine",
        "levels": [
            {"level": 1, "town_hall_required": 1, "hitpoints": 75},
            {"level": 2, "town_hall_required": 1, "hitpoints": 150},
            {"level": 3, "town_hall_required": 2, "hitpoints": 300},
            {"level": 4, "town_hall_required": 2, "hitpoints": 400},
            {"level": 5, "town_hall_required": 3, "hitpoints": 500},
            {"level": 6, "town_hall_required": 3, "hitpoints": 550},
            {"level": 7, "town_hall_required": 4, "hitpoints": 600},
            {"level": 8, "town_hall_required": 4, "hitpoints": 660},
            {"level": 9, "town_hall_required": 5, "hitpoints": 720},
            {"level": 10, "town_hall_required": 5, "hitpoints": 780}
        ],
        "max_level_by_town_hall": {
            "1": 2, "2": 4, "3": 6, "4": 8, "5": 10
        }
    },

    "gold_storage": {
        "source_url": f"{SOURCE}/gold-storage",
        "levels": [
            {"level": 1, "town_hall_required": 1, "hitpoints": 150},
            {"level": 2, "town_hall_required": 2, "hitpoints": 300},
            {"level": 3, "town_hall_required": 2, "hitpoints": 450},
            {"level": 4, "town_hall_required": 3, "hitpoints": 600},
            {"level": 5, "town_hall_required": 3, "hitpoints": 800},
            {"level": 6, "town_hall_required": 3, "hitpoints": 1000},
            {"level": 7, "town_hall_required": 4, "hitpoints": 1250},
            {"level": 8, "town_hall_required": 4, "hitpoints": 1500},
            {"level": 9, "town_hall_required": 5, "hitpoints": 1700}
        ],
        "max_level_by_town_hall": {
            "1": 1, "2": 3, "3": 6, "4": 8, "5": 9
        }
    },

    "army_camp": {
        "source_url": f"{SOURCE}/army-camp",
        "levels": [
            {"level": 1, "town_hall_required": 1, "hitpoints": 100},
            {"level": 2, "town_hall_required": 2, "hitpoints": 150},
            {"level": 3, "town_hall_required": 3, "hitpoints": 200},
            {"level": 4, "town_hall_required": 4, "hitpoints": 250},
            {"level": 5, "town_hall_required": 5, "hitpoints": 300}
        ],
        "max_level_by_town_hall": {
            "1": 1, "2": 2, "3": 3, "4": 4, "5": 5
        }
    },

    "barracks": {
        "source_url": f"{SOURCE}/barracks",
        "levels": [
            {"level": 1, "town_hall_required": 1, "hitpoints": 100},
            {"level": 2, "town_hall_required": 1, "hitpoints": 200},
            {"level": 3, "town_hall_required": 1, "hitpoints": 250},
            {"level": 4, "town_hall_required": 2, "hitpoints": 300},
            {"level": 5, "town_hall_required": 3, "hitpoints": 360},
            {"level": 6, "town_hall_required": 4, "hitpoints": 420},
            {"level": 7, "town_hall_required": 5, "hitpoints": 500}
        ],
        "max_level_by_town_hall": {
            "1": 3, "2": 4, "3": 5, "4": 6, "5": 7
        }
    },

    "laboratory": {
        "source_url": f"{SOURCE}/laboratory",
        "levels": [
            {"level": 1, "town_hall_required": 3, "hitpoints": 500},
            {"level": 2, "town_hall_required": 4, "hitpoints": 550},
            {"level": 3, "town_hall_required": 5, "hitpoints": 600}
        ],
        "max_level_by_town_hall": {
            "1": None, "2": None, "3": 1, "4": 2, "5": 3
        }
    },

    "wall": {
        "source_url": f"{SOURCE}/wall",
        "levels": [
            {"level": 1, "town_hall_required": 2, "hitpoints": 100},
            {"level": 2, "town_hall_required": 2, "hitpoints": 200},
            {"level": 3, "town_hall_required": 3, "hitpoints": 400},
            {"level": 4, "town_hall_required": 4, "hitpoints": 800},
            {"level": 5, "town_hall_required": 5, "hitpoints": 1200}
        ],
        "max_level_by_town_hall": {
            "1": None, "2": 2, "3": 3, "4": 4, "5": 5
        }
    },

    "spell_factory": {
        "source_url": f"{SOURCE}/spell-factory",
        "levels": [],
        "max_level_by_town_hall": {
            "1": None, "2": None, "3": None, "4": None, "5": 1
        }
    },

    "elixir_collector": {
        "source_url": f"{SOURCE}/elixir-collector",
        "levels": [],
        "max_level_by_town_hall": {
            "1": 2, "2": 4, "3": 6, "4": 8, "5": 10
        }
    },

    "elixir_storage": {
        "source_url": f"{SOURCE}/elixir-storage",
        "levels": [],
        "max_level_by_town_hall": {
            "1": 1, "2": 3, "3": 6, "4": 8, "5": 9
        }
    }
}


def main():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        database = json.load(file)

    records = {
        record["id"]: record
        for record in database["records"]
    }

    for building_id, data in BUILDING_DATA.items():
        if building_id not in records:
            print(f"NOT FOUND: {building_id}")
            continue

        record = records[building_id]

        # Preserve existing records and defensive statistics.
        if data["levels"]:
            record["levels"] = data["levels"]

        record["max_level_by_town_hall"] = (
            data["max_level_by_town_hall"]
        )

        record["data_source"] = {
            "url": data["source_url"],
            "verification_status": (
                "community_reference"
                if data["levels"]
                else "pending_level_statistics"
            )
        }

        record["combat_profile"] = {
            "is_defensive": False,
            "damage_type": None,
            "targets_ground": None,
            "targets_air": None,
            "range_tiles": None
        }

        print(f"UPDATED: {building_id}")

    # Add Bomb's combat properties separately.
    if "bomb" in records:
        bomb = records["bomb"]
        bomb["levels"] = [
            {
                "level": 1,
                "town_hall_required": 3,
                "damage": 20
            },
            {
                "level": 2,
                "town_hall_required": 3,
                "damage": 24
            },
            {
                "level": 3,
                "town_hall_required": 5,
                "damage": 29
            }
        ]
        bomb["combat_profile"] = {
            "is_defensive": False,
            "damage_type": "area_splash",
            "targets_ground": True,
            "targets_air": False,
            "trigger_radius_tiles": 1.5,
            "damage_radius_tiles": 3
        }
        bomb["data_source"] = {
            "url": f"{SOURCE}/bomb",
            "verification_status": "community_reference"
        }
        print("UPDATED: bomb")

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(database, file, indent=2)

    print("\nBuilding database updated successfully.")


if __name__ == "__main__":
    main()
