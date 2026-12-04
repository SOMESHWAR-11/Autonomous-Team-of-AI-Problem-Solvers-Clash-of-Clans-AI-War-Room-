@'
from pathlib import Path

path = Path("backend/data/game/DATA_SOURCES.md")

content = """# Clash of Clans Game Knowledge Database

## 1. Purpose

This database provides structured Clash of Clans Home Village game information for the AI War Room project.

The future strategy engine will use this information to evaluate enemy-base threats, troop compatibility, defensive capabilities, army composition, and attack recommendations.

## 2. Current scope

- Village: Home Village
- Supported Town Hall levels: TH1–TH5
- Buildings: 21 building types
- Troops: 7 regular Elixir troop types
- Spells: Lightning Spell
- Town Hall progression: TH1–TH5

### Troops

Barbarian, Archer, Giant, Goblin, Wall Breaker, Balloon, Wizard.

### Buildings

Town Hall, Cannon, Archer Tower, Mortar, Air Defense, Wizard Tower, Gold Mine, Elixir Collector, Gold Storage, Elixir Storage, Army Camp, Barracks, Laboratory, Spell Factory, Builder's Hut, Wall, Bomb, Spring Trap, Hero Hall, Air Bomb, Clan Castle.

## 3. Database files

| File | Purpose |
|---|---|
| buildings.json | Building levels, hitpoints, defensive profiles, trap mechanics and Town Hall availability |
| troops.json | Troop levels, hitpoints, damage, movement, targeting and housing space |
| spells.json | Spell levels, damage, housing space and research information |
| town_halls.json | Town Hall progression, troop unlocks and army capacities |
| metadata.json | Dataset scope, version, reference date and verification policy |

## 4. Important data-model distinctions

### Troops

- movement_type: whether a troop moves on the ground or through the air.
- targets: the target types the troop can attack.
- preferred_target: the target category the troop prioritizes.
- attack_type: the attack mechanic, such as single-target or area damage.

These fields describe different mechanics and must not be treated as interchangeable.

### Defensive buildings

Combat profiles describe defensive range, attack speed, attack type and target capabilities. Damage-per-second values should be consistent with damage per hit divided by attack interval.

### Traps

Trap mechanics use trap_profile rather than defensive combat_profile.

Area-splash traps require a damage radius. Single-target traps do not automatically require one. Spring Trap uses its special knockback/ejection behavior and should not be simulated as an ordinary damage trap.

## 5. Sources and verification policy

The JSON records include source references and verification-status fields.

The dataset uses community-maintained references and game-data-related sources. Sources include ClashPerk, ClashMasters, Clash Ninja, Clash of Clans Wiki/Fandom references, Keepwatch and other references recorded in individual records.

A source URL does not automatically mean every field in that record has been independently verified.

Verification labels distinguish between:
- Source reference recorded, field-level cross-check pending.
- Community references cross-checked, but not independently verified in-game.
- Disputed or incomplete source references.

Do not describe the entire database as officially verified or fully accurate. Individual values require further field-level checking against reliable current game data.

## 6. Unknown values and limitations

- Unknown or unavailable values should be represented as null rather than invented.
- The current dataset is limited to TH1–TH5 and the listed troop, spell and building records.
- It is not a complete database of every Clash of Clans unit, building, level or mechanic.
- Hidden traps cannot reliably be identified from an ordinary enemy-base screenshot. The AI must distinguish confirmed observations from inferred risks.
- Game balance updates can make stored values outdated. The reference date in metadata must be considered when using the data.
- Structural validation does not prove that game statistics are correct.

## 7. Validation

Run the Phase 2 validator from the repository root:

```powershell
python backend/scripts/validate_phase2_data.py