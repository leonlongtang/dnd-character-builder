"""Character validation: ability scores, required fields. Returns list of error messages."""

STANDARD_ARRAY_SUM = 15 + 14 + 13 + 12 + 10 + 8  # 72
ABILITY_KEYS = {"str", "dex", "con", "int", "wis", "cha"}


def validate_character(payload: dict) -> list[str]:
    """
    Validate character payload. Returns list of human-readable errors (empty if valid).
    Checks: name, race_index, class_index, ability_scores (exactly 6, sum 72 for standard array), skill_proficiencies.
    """
    errors: list[str] = []

    name = payload.get("name")
    if not name or not str(name).strip():
        errors.append("Name is required.")

    if not payload.get("race_index"):
        errors.append("Race is required.")
    if not payload.get("class_index"):
        errors.append("Class is required.")

    level = payload.get("level", 1)
    if not isinstance(level, int) or level < 1:
        errors.append("Level must be at least 1.")

    ability_scores = payload.get("ability_scores")
    if not isinstance(ability_scores, dict):
        errors.append("Ability scores must be an object.")
    else:
        keys = set(ability_scores.keys())
        if keys != ABILITY_KEYS:
            missing = ABILITY_KEYS - keys
            extra = keys - ABILITY_KEYS
            if missing:
                errors.append(f"Ability scores missing: {', '.join(sorted(missing))}.")
            if extra:
                errors.append(f"Ability scores unknown: {', '.join(sorted(extra))}.")
        else:
            values = [int(ability_scores[k]) for k in ABILITY_KEYS]
            if sum(values) != STANDARD_ARRAY_SUM:
                errors.append(
                    f"Ability scores must sum to {STANDARD_ARRAY_SUM} (standard array). Got {sum(values)}."
                )
            if not all(1 <= v <= 30 for v in values):
                errors.append("Each ability score must be between 1 and 30.")

    skill_proficiencies = payload.get("skill_proficiencies")
    if not isinstance(skill_proficiencies, list):
        errors.append("Skill proficiencies must be a list.")
    else:
        if not all(isinstance(s, str) for s in skill_proficiencies):
            errors.append("All skill proficiencies must be strings.")

    spells = payload.get("spells", [])
    if not isinstance(spells, list):
        errors.append("Spells must be a list.")
    else:
        if not all(isinstance(s, str) for s in spells):
            errors.append("All spell entries must be strings (spell index).")

    return errors
