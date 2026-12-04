
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "game"

TROOP_SOURCE = "https://cocwiki.com/troops"
MAX_LEVEL_SOURCE = "https://cocwarbase.com/troop-max-levels/"
SPEED_SOURCE = "https://clashofclans.fandom.com/wiki/Troop_Movement_Speed"

# TH1-TH5 regular Home Village Elixir troops.
# HP and DPS are level-specific.
# Movement speed uses the game's displayed speed units.

troops = [
    {
        "id": "barbarian",
        "name": "Barbarian",
        "unlock_town_hall": 1,
        "barracks_level_required": 1,
        "housing_space": 1,
        "movement_speed": 18,
        "attack_type": "melee",
        "targets": "ground",
        "attack_range_tiles": 0.4,
        "attack_speed_seconds": 1.0,
        "max_level_by_town_hall": {
            "1": 1, "2": 1, "3": 2, "4": 2, "5": 3
        },
        "levels": [
            {"level": 1, "hitpoints": 45, "damage_per_second": 9, "damage_per_hit": 9},
            {"level": 2, "hitpoints": 54, "damage_per_second": 12, "damage_per_hit": 12},
            {"level": 3, "hitpoints": 65, "damage_per_second": 15, "damage_per_hit": 15}
        ],
        "source_urls": [
            "https://clashofclans.fandom.com/wiki/Barbarian",
            MAX_LEVEL_SOURCE,
            SPEED_SOURCE
        ]
    },
    {
        "id": "archer",
        "name": "Archer",
        "unlock_town_hall": 1,
        "barracks_level_required": 2,
        "housing_space": 1,
        "movement_speed": 24,
        "attack_type": "ranged_single_target",
        "targets": "ground_and_air",
        "attack_range_tiles": 3.5,
        "attack_speed_seconds": 1.0,
        "max_level_by_town_hall": {
            "1": 1, "2": 1, "3": 2, "4": 2, "5": 3
        },
        "levels": [
            {"level": 1, "hitpoints": 22, "damage_per_second": 8, "damage_per_hit": 8},
            {"level": 2, "hitpoints": 26, "damage_per_second": 10, "damage_per_hit": 10},
            {"level": 3, "hitpoints": 29, "damage_per_second": 13, "damage_per_hit": 13}
        ],
        "source_urls": [
            "https://clashofclans.fandom.com/wiki/Archer",
            MAX_LEVEL_SOURCE,
            SPEED_SOURCE
        ]
    },
    {
        "id": "giant",
        "name": "Giant",
        "unlock_town_hall": 1,
        "barracks_level_required": 3,
        "housing_space": 5,
        "movement_speed": 12,
        "attack_type": "melee",
        "preferred_target": "defenses",
        "targets": "ground",
        "attack_range_tiles": 1,
        "attack_speed_seconds": 2.0,
        "max_level_by_town_hall": {
            "1": 1, "2": 1, "3": 1, "4": 2, "5": 2
        },
        "levels": [
            {"level": 1, "hitpoints": 400, "damage_per_second": 12, "damage_per_hit": 24},
            {"level": 2, "hitpoints": 500, "damage_per_second": 15, "damage_per_hit": 30}
        ],
        "source_urls": [
            "https://clashofclans.fandom.com/wiki/Giant",
            MAX_LEVEL_SOURCE,
            SPEED_SOURCE
        ]
    },
    {
        "id": "goblin",
        "name": "Goblin",
        "unlock_town_hall": 2,
        "barracks_level_required": 4,
        "housing_space": 1,
        "movement_speed": 32,
        "attack_type": "melee",
        "preferred_target": "resources",
        "targets": "ground",
        "attack_range_tiles": 0.4,
        "attack_speed_seconds": 1.0,
        "max_level_by_town_hall": {
            "1": None, "2": 1, "3": 2, "4": 2, "5": 3
        },
        "levels": [
            {"level": 1, "hitpoints": 25, "damage_per_second": 11, "damage_per_hit": 11},
            {"level": 2, "hitpoints": 30, "damage_per_second": 14, "damage_per_hit": 14},
            {"level": 3, "hitpoints": 36, "damage_per_second": 19, "damage_per_hit": 19}
        ],
        "source_urls": [
            "https://clashofclans.fandom.com/wiki/Goblin",
            MAX_LEVEL_SOURCE,
            SPEED_SOURCE
        ]
    },
    {
        "id": "wall_breaker",
        "name": "Wall Breaker",
        "unlock_town_hall": 3,
        "barracks_level_required": 5,
        "housing_space": 2,
        "movement_speed": 24,
        "attack_type": "area_splash",
        "preferred_target": "walls",
        "targets": "ground",
        "attack_range_tiles": 1,
        "attack_speed_seconds": 1.0,
        "max_level_by_town_hall": {
            "1": None, "2": None, "3": 1, "4": 2, "5": 2
        },
        "levels": [
            {
                "level": 1,
                "hitpoints": 20,
                "damage_per_second": 10,
                "damage_per_hit": 10,
                "damage_vs_walls": 400,
                "death_damage": 6
            },
            {
                "level": 2,
                "hitpoints": 24,
                "damage_per_second": 20,
                "damage_per_hit": 20,
                "damage_vs_walls": 800,
                "death_damage": 9
            }
        ],
        "source_urls": [
            "https://wiki.clashperk.com/troops/wall-breaker",
            MAX_LEVEL_SOURCE,
            SPEED_SOURCE
        ]
    },
    {
        "id": "balloon",
        "name": "Balloon",
        "unlock_town_hall": 4,
        "barracks_level_required": 6,
        "housing_space": 5,
        "movement_speed": 10,
        "attack_type": "area_splash",
        "preferred_target": "defenses",
        "targets": "ground",
        "attack_range_tiles": 0.5,
        "attack_speed_seconds": 3.0,
        "max_level_by_town_hall": {
            "1": None, "2": None, "3": None, "4": 1, "5": 2
        },
        "levels": [
            {
                "level": 1,
                "hitpoints": 150,
                "damage_per_second": 25,
                "damage_per_hit": 75,
                "death_damage": 25
            },
            {
                "level": 2,
                "hitpoints": 180,
                "damage_per_second": 32,
                "damage_per_hit": 96,
                "death_damage": 32
            }
        ],
        "source_urls": [
            "https://clashofclans.fandom.com/wiki/Balloon",
            MAX_LEVEL_SOURCE,
            SPEED_SOURCE
        ]
    },
    {
        "id": "wizard",
        "name": "Wizard",
        "unlock_town_hall": 5,
        "barracks_level_required": 7,
        "housing_space": 4,
        "movement_speed": 16,
        "attack_type": "area_splash",
        "targets": "ground_and_air",
        "attack_range_tiles": 3,
        "attack_speed_seconds": 1.5,
        "max_level_by_town_hall": {
            "1": None, "2": None, "3": None, "4": None, "5": 2
        },
        "levels": [
            {"level": 1, "hitpoints": 75, "damage_per_second": 50, "damage_per_hit": 75},
            {"level": 2, "hitpoints": 90, "damage_per_second": 70, "damage_per_hit": 105}
        ],
        "source_urls": [
            "https://clashofclans.fandom.com/wiki/Wizard",
            MAX_LEVEL_SOURCE,
            SPEED_SOURCE
        ]
    }
]

troop_database = {
    "category": "troops",
    "village": "home",
    "town_hall_scope": [1, 2, 3, 4, 5],
    "data_status": "community_sources_pending_in_game_verification",
    "units": {
        "hitpoints": "HP",
        "damage_per_second": "damage_per_second",
        "damage_per_hit": "damage_per_attack",
        "movement_speed": "in_game_speed_units",
        "attack_range_tiles": "tiles",
        "attack_speed_seconds": "seconds"
    },
    "records": troops
}

spells = {
    "category": "spells",
    "village": "home",
    "town_hall_scope": [1, 2, 3, 4, 5],
    "records": [
        {
            "id": "lightning_spell",
            "name": "Lightning Spell",
            "spell_type": "elixir",
            "unlock_town_hall": 5,
            "spell_factory_level_required": 1,
            "housing_space": 1,
            "radius_tiles": 2,
            "effect": {
                "type": "area_damage_and_stun",
                "stun_duration_seconds": 0.1
            },
            "levels": [
                {
                    "level": 1,
                    "damage": 150
                }
            ],
            "max_level_by_town_hall": {
                "1": None,
                "2": None,
                "3": None,
                "4": None,
                "5": None
            },
            "source_urls": [
                "https://wiki.clashperk.com/spells/lightning-spell",
                "https://cocwiki.com/spells/lightning-spell"
            ],
            "verification_status": "level_1_data_sourced_max_th5_cap_pending"
        }
    ]
}

town_halls = {
    "category": "town_hall_progression",
    "village": "home",
    "records": [
        {
            "town_hall_level": 1,
            "laboratory_max_level": None,
            "new_troops": ["barbarian", "archer", "giant"],
            "available_troops": ["barbarian", "archer", "giant"],
            "new_spells": []
        },
        {
            "town_hall_level": 2,
            "laboratory_max_level": None,
            "new_troops": ["goblin"],
            "available_troops": ["barbarian", "archer", "giant", "goblin"],
            "new_spells": []
        },
        {
            "town_hall_level": 3,
            "laboratory_max_level": 1,
            "new_troops": ["wall_breaker"],
            "available_troops": [
                "barbarian", "archer", "giant", "goblin", "wall_breaker"
            ],
            "new_spells": []
        },
        {
            "town_hall_level": 4,
            "laboratory_max_level": 2,
            "new_troops": ["balloon"],
            "available_troops": [
                "barbarian", "archer", "giant", "goblin",
                "wall_breaker", "balloon"
            ],
            "new_spells": []
        },
        {
            "town_hall_level": 5,
            "laboratory_max_level": 3,
            "new_troops": ["wizard"],
            "available_troops": [
                "barbarian", "archer", "giant", "goblin",
                "wall_breaker", "balloon", "wizard"
            ],
            "new_spells": ["lightning_spell"]
        }
    ],
    "source_urls": [
        "https://cocwarbase.com/troop-max-levels/",
        "https://www.clash.ninja/guides/max-levels-for-each-th",
        "https://clashofclans.fandom.com/wiki/Spell_Factory"
    ]
}


def write_json(filename, data):
    path = DATA_DIR / filename
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
    print(f"CREATED: {filename}")


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    write_json("troops.json", troop_database)
    write_json("spells.json", spells)
    write_json("town_halls.json", town_halls)

    print("\nPhase 2.3 to 2.6 datasets created.")


if __name__ == "__main__":
    main()
