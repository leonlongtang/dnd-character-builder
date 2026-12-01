"""Species sub-choices (2024 SRD 5.2). ``spells`` are spell names granted by the option."""

from dataclasses import dataclass


@dataclass(frozen=True)
class SpeciesOption:
    name: str
    text: str
    spells: tuple[str, ...] = ()


def _o(name: str, text: str, *spells: str) -> SpeciesOption:
    return SpeciesOption(name, text, spells)


DRAGONBORN_ANCESTRY = {
    c: _o(f"{c} Dragon", f"Breath Weapon and Damage Resistance use {d} damage.")
    for c, d in {
        "black": "Acid", "blue": "Lightning", "brass": "Fire", "bronze": "Lightning", "copper": "Acid",
        "gold": "Fire", "green": "Poison", "red": "Fire", "silver": "Cold", "white": "Cold",
    }.items()
}

ELF_LINEAGE = {
    "drow": _o("Drow", "Darkvision 120 ft. Faerie Fire at level 3, Darkness at level 5.", "Dancing Lights"),
    "high_elf": _o("High Elf", "Prestidigitation cantrip (swappable on long rest). Detect Magic at level 3, Misty Step at level 5.", "Prestidigitation"),
    "wood_elf": _o("Wood Elf", "Speed 35 ft. Longstrider at level 3, Pass without Trace at level 5.", "Druidcraft"),
}

GNOME_LINEAGE = {
    "forest_gnome": _o("Forest Gnome", "Speak with Animals, always prepared.", "Minor Illusion"),
    "rock_gnome": _o("Rock Gnome", "Mending and Prestidigitation, plus a Tiny clockwork device.", "Mending", "Prestidigitation"),
}

GOLIATH_ANCESTRY = {
    "cloud": _o("Cloud Giant", "Cloud's Jaunt: Bonus Action teleport 30 ft."),
    "fire": _o("Fire Giant", "Fire's Burn: extra 1d10 Fire damage on a hit."),
    "frost": _o("Frost Giant", "Frost's Chill: extra 1d6 Cold damage and Speed reduction."),
    "hill": _o("Hill Giant", "Hill's Tumble: knock a Large or smaller target Prone."),
    "stone": _o("Stone Giant", "Stone's Endurance: Reaction to reduce damage by 1d12 + Con."),
    "storm": _o("Storm Giant", "Storm's Thunder: Reaction for 1d8 Thunder damage."),
}

TIEFLING_LEGACY = {
    "abyssal": _o("Abyssal", "Resistance to Poison. Ray of Sickness at level 3, Hold Person at level 5.", "Poison Spray"),
    "chthonic": _o("Chthonic", "Resistance to Necrotic. False Life at level 3, Ray of Enfeeblement at level 5.", "Chill Touch"),
    "infernal": _o("Infernal", "Resistance to Fire. Hellish Rebuke at level 3, Darkness at level 5.", "Fire Bolt"),
}

HUMAN_SIZES = ("Medium", "Small")
HUMAN_RESOURCEFUL = "Heroic Inspiration after each Long Rest."
HUMAN_SKILLFUL = "Proficiency in one skill of your choice."
HUMAN_VERSATILE = "One Origin feat of your choice."

# (species name, SpeciesChoices field) -> options
SPECIES_OPTIONS: dict[str, tuple[str, dict[str, SpeciesOption]]] = {
    "Dragonborn": ("ancestry", DRAGONBORN_ANCESTRY),
    "Elf": ("lineage", ELF_LINEAGE),
    "Gnome": ("lineage", GNOME_LINEAGE),
    "Goliath": ("ancestry", GOLIATH_ANCESTRY),
    "Tiefling": ("legacy", TIEFLING_LEGACY),
}
