import json
from pathlib import Path

ROOT = Path("backend/data/game")
ERRORS = []
WARNINGS = []

def load(filename):
    path = ROOT / filename
    if not path.exists():
        ERRORS.append(f"Missing file: {path}")
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        ERRORS.append(f"Invalid JSON in {filename}: {exc}")
        return {}

def error(message):
    ERRORS.append(message)

def warning(message):
    WARNINGS.append(message)

def positive(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0

troop_data = load("troops.json")
spell_data = load("spells.json")
town_data = load("town_halls.json")
metadata = load("metadata.json")
buildings = load("buildings.json").get("records", [])

troops = troop_data.get("records", [])
spells = spell_data.get("records", [])
town_halls = town_data.get("records", [])

print("PHASE 2 COMPREHENSIVE DATABASE VALIDATION")
print("=" * 55)

# 1. Required database records
expected_troops = {
    "barbarian", "archer", "giant", "goblin",
    "wall_breaker", "balloon", "wizard"
}
actual_troops = {x.get("id") for x in troops}

if actual_troops != expected_troops:
    error(f"Troop record mismatch. Found: {actual_troops}")
else:
    print("PASS: All 7 expected troop records found")

if len(spells) != 1 or spells[0].get("id") != "lightning_spell":
    error("Expected exactly one Lightning Spell record")
else:
    print("PASS: Lightning Spell record found")

if {x.get("town_hall_level") for x in town_halls} != {1, 2, 3, 4, 5}:
    error("Town Hall records must cover TH1 through TH5")
else:
    print("PASS: Town Hall 1–5 records found")

# 2. Troop validation
required_troop_fields = [
    "id", "name", "unlock_town_hall",
    "barracks_level_required", "housing_space",
    "movement_speed", "movement_type", "attack_type", "targets",
    "preferred_target",
    "attack_range_tiles", "attack_speed_seconds",
    "max_level_by_town_hall", "levels", "source_urls"
]

for troop in troops:
    name = troop.get("name", troop.get("id", "Unknown"))

    for field in required_troop_fields:
        if field not in troop or troop[field] is None:
            error(f"{name}: missing required field '{field}'")

    for field in [
        "housing_space", "movement_speed",
        "attack_range_tiles", "attack_speed_seconds"
    ]:
        if not positive(troop.get(field)):
            error(f"{name}: invalid {field}")

    if troop.get("movement_type") not in {"ground", "air"}:
        error(f"{name}: invalid movement_type")

    allowed_preferred_targets = {"any", "defenses", "resources", "walls"}
    if troop.get("preferred_target") not in allowed_preferred_targets:
        error(f"{name}: invalid preferred_target")

    levels = troop.get("levels", [])
    numbers = [x.get("level") for x in levels]

    if not levels or numbers != list(range(1, len(levels) + 1)):
        error(f"{name}: levels must be consecutive starting at 1")

    for level in levels:
        for field in [
            "hitpoints", "damage_per_second", "damage_per_hit"
        ]:
            if not positive(level.get(field)):
                error(f"{name} L{level.get('level')}: invalid {field}")

    caps = troop.get("max_level_by_town_hall", {})
    for th in range(1, 6):
        cap = caps.get(str(th))
        unlocked = troop.get("unlock_town_hall", 99) <= th

        if unlocked and not isinstance(cap, int):
            error(f"{name}: missing numeric max-level cap at TH{th}")
        elif not unlocked and cap is not None:
            error(f"{name}: should not have a level cap before unlock at TH{th}")
        elif isinstance(cap, int) and not (1 <= cap <= len(levels)):
            error(f"{name}: invalid max-level cap at TH{th}: {cap}")

    if not troop.get("source_urls"):
        error(f"{name}: missing source URLs")

    print(f"CHECKED: {name} ({len(levels)} levels)")

# 3. Spell validation
if spells:
    spell = spells[0]
    name = spell.get("name", "Unknown Spell")

    required_spell_fields = [
        "id", "name", "spell_type", "unlock_town_hall",
        "spell_factory_level_required", "housing_space",
        "radius_tiles", "effect", "levels",
        "max_level_by_town_hall", "source_urls"
    ]

    for field in required_spell_fields:
        if field not in spell or spell[field] is None:
            error(f"{name}: missing required field '{field}'")

    levels = spell.get("levels", [])
    numbers = [x.get("level") for x in levels]

    if numbers != list(range(1, len(levels) + 1)):
        error(f"{name}: levels must be consecutive starting at 1")

    for level in levels:
        if not positive(level.get("damage")):
            error(f"{name} L{level.get('level')}: invalid damage")

        lab = level.get("laboratory_level_required")
        if lab is not None and not positive(lab):
            error(f"{name} L{level.get('level')}: invalid laboratory requirement")

    caps = spell.get("max_level_by_town_hall", {})
    for th in range(1, 6):
        cap = caps.get(str(th))
        unlocked = spell.get("unlock_town_hall", 99) <= th

        if unlocked and not isinstance(cap, int):
            error(f"{name}: missing numeric cap at TH{th}")
        elif not unlocked and cap is not None:
            error(f"{name}: unexpected cap before unlock at TH{th}")
        elif isinstance(cap, int) and not (1 <= cap <= len(levels)):
            error(f"{name}: invalid cap at TH{th}")

    if not spell.get("source_urls"):
        error(f"{name}: missing source URLs")

    print(f"CHECKED: {name} ({len(levels)} levels)")

# 4. Town Hall progression and capacity validation
town_halls.sort(key=lambda x: x.get("town_hall_level", 0))

expected_capacities = {
    1: (1, 20, 20, 0, 0),
    2: (1, 30, 30, 0, 0),
    3: (2, 35, 70, 10, 0),
    4: (2, 40, 80, 15, 0),
    5: (3, 45, 135, 15, 2)
}

previous_troops = set()

for record in town_halls:
    th = record["town_hall_level"]
    available = set(record.get("available_troops", []))
    new_troops = set(record.get("new_troops", []))

    expected_available = {
        troop["id"] for troop in troops
        if troop.get("unlock_town_hall", 99) <= th
    }

    if available != expected_available:
        error(f"TH{th}: available troop list does not match troop unlock records")

    if new_troops != expected_available - previous_troops:
        error(f"TH{th}: new troop list does not match progression")

    previous_troops = expected_available

    values = (
        record.get("army_camp_count"),
        record.get("army_camp_capacity"),
        record.get("army_capacity"),
        record.get("clan_castle_capacity"),
        record.get("spell_storage_capacity")
    )

    if values != expected_capacities[th]:
        error(f"TH{th}: capacity values do not match expected configuration")

    camp_count = record.get("army_camp_count", 0)
    camp_capacity = record.get("army_camp_capacity", 0)

    if camp_count * camp_capacity != record.get("army_capacity"):
        error(f"TH{th}: army capacity calculation is incorrect")

    print(
        f"CHECKED: TH{th} | Army {record.get('army_capacity')} | "
        f"Clan Castle {record.get('clan_castle_capacity')} | "
        f"Spell storage {record.get('spell_storage_capacity')}"
    )

# 5. Spell progression consistency
if spells and town_halls:
    spell = spells[0]
    spell_unlock = spell.get("unlock_town_hall")

    for record in town_halls:
        th = record["town_hall_level"]
        expected = [spell["id"]] if spell_unlock <= th else []

        if set(record.get("new_spells", [])) != set(expected):
            error(f"TH{th}: new spell progression is inconsistent")

        cap = spell.get("max_level_by_town_hall", {}).get(str(th))
        if cap is not None:
            lab_max = record.get("laboratory_max_level")
            required_lab = next(
                (
                    x.get("laboratory_level_required")
                    for x in spell["levels"]
                    if x.get("level") == cap
                ),
                None
            )

            if required_lab is not None and (
                lab_max is None or required_lab > lab_max
            ):
                error(f"TH{th}: spell level exceeds laboratory progression")

# 6. Building database validation
expected_building_ids = {
    "town_hall", "cannon", "archer_tower", "mortar",
    "air_defense", "wizard_tower", "gold_mine",
    "elixir_collector", "gold_storage", "elixir_storage",
    "army_camp", "barracks", "laboratory", "spell_factory",
    "builders_hut", "wall", "bomb", "spring_trap",
    "hero_hall", "air_bomb", "clan_castle"
}

actual_building_ids = {b.get("id") for b in buildings}

if actual_building_ids != expected_building_ids:
    error("Building records do not match the expected 21 building IDs")
else:
    print("PASS: All 21 expected building records found")

for building in buildings:
    name = building.get("name", building.get("id", "Unknown"))
    building_id = building.get("id")

    for field in ["id", "name", "category", "unlocked_at_town_hall",
                  "levels", "max_level_by_town_hall", "source"]:
        if field not in building or building[field] is None:
            error(f"{name}: missing required building field '{field}'")

    unlock = building.get("unlocked_at_town_hall")
    if not isinstance(unlock, int) or isinstance(unlock, bool) or not 1 <= unlock <= 5:
        error(f"{name}: invalid unlocked_at_town_hall")

    source = building.get("source", {})
    if not isinstance(source, dict) or not source.get("url"):
        error(f"{name}: missing primary source URL")

    levels = building.get("levels", [])
    numbers = [x.get("level") for x in levels]

    if not levels or numbers != list(range(1, len(levels) + 1)):
        error(f"{name}: levels must be consecutive starting at 1")

    for level in levels:
        level_number = level.get("level")
        required_th = level.get("town_hall_required")

        if not isinstance(required_th, int) or isinstance(required_th, bool) or not 1 <= required_th <= 5:
            error(f"{name} L{level_number}: invalid town_hall_required")

        if building.get("category") == "trap":
            damage = level.get("damage")
            if not isinstance(damage, (int, float)) or isinstance(damage, bool) or damage < 0:
                error(f"{name} L{level_number}: invalid trap damage")
        else:
            if not positive(level.get("hitpoints")):
                error(f"{name} L{level_number}: invalid hitpoints")

    caps = building.get("max_level_by_town_hall", {})

    for th in range(1, 6):
        available_levels = [
            x["level"] for x in levels
            if isinstance(x.get("town_hall_required"), int)
            and x["town_hall_required"] <= th
        ]
        expected_cap = max(available_levels) if available_levels else None
        actual_cap = caps.get(str(th))

        if actual_cap != expected_cap:
            error(
                f"{name}: TH{th} max-level cap mismatch "
                f"(stored={actual_cap}, expected={expected_cap})"
            )

    if building.get("category") == "trap":
        profile = building.get("trap_profile", {})
        required_profile_fields = [
            "damage_type", "targets_ground", "targets_air",
            "trigger_radius_tiles"
        ]

        if profile.get("damage_type") == "area_splash":
            required_profile_fields.append("damage_radius_tiles")

        for field in required_profile_fields:
            if field not in profile or profile[field] is None:
                error(f"{name}: trap_profile missing '{field}'")

        if profile.get("damage_type") not in {"single", "area_splash"}:
            error(f"{name}: invalid trap damage_type")

        for field in ["targets_ground", "targets_air"]:
            if not isinstance(profile.get(field), bool):
                error(f"{name}: trap_profile {field} must be boolean")

        radius_fields = ["trigger_radius_tiles"]

        if profile.get("damage_type") == "area_splash":
            radius_fields.append("damage_radius_tiles")

        for field in radius_fields:
            if not positive(profile.get(field)):
                error(f"{name}: invalid trap_profile {field}")

        if "combat_profile" in building:
            error(f"{name}: trap mechanics must use trap_profile, not combat_profile")

    # Verify defensive damage-per-second calculations.
    profile = building.get("combat_profile", {})
    interval = profile.get("attack_speed_seconds")

    if interval is not None:
        if not positive(interval):
            error(f"{name}: invalid attack_speed_seconds")

        for level in levels:
            hit_damage = level.get("damage_per_hit")
            stored_dps = level.get("damage_per_second")

            if hit_damage is not None and stored_dps is not None and positive(interval):
                calculated_dps = hit_damage / interval
                if abs(calculated_dps - stored_dps) > 0.11:
                    error(
                        f"{name} L{level.get('level')}: DPS mismatch "
                        f"(stored={stored_dps}, calculated={calculated_dps:.2f})"
                    )

    print(f"CHECKED BUILDING: {name} ({len(levels)} levels)")

# 7. Metadata and source policy
if not metadata:
    error("Metadata file is empty or unavailable")
else:
    for field in [
        "dataset_name", "dataset_version", "game",
        "supported_town_halls", "primary_source",
        "verification_policy", "verification_status"
    ]:
        if field not in metadata:
            error(f"Metadata missing field: {field}")

    if metadata.get("supported_town_halls") != [1, 2, 3, 4, 5]:
        error("Metadata supported Town Hall scope is incorrect")

    policy = metadata.get("verification_policy", {})
    if (
        policy.get("unverified_records_allowed") is False
        and "pending" in str(metadata.get("verification_status", "")).lower()
    ):
        warning(
            "Metadata policy says unverified records are disallowed, "
            "but verification status is pending. Reconcile this policy."
        )

# 7. Final report
print("\n" + "=" * 55)
print("ERRORS:", len(ERRORS))
for item in ERRORS:
    print("FAIL:", item)

print("\nWARNINGS:", len(WARNINGS))
for item in WARNINGS:
    print("WARNING:", item)

if ERRORS:
    print("\nVALIDATION FAILED")
    raise SystemExit(1)

print("\nSTRUCTURAL AND CROSS-REFERENCE VALIDATION PASSED")
print("Note: This does not independently verify game statistics.")
