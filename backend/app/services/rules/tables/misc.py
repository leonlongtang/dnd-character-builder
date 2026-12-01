"""Alignments and languages."""

ALIGNMENTS: tuple[str, ...] = (
    "Lawful Good",
    "Neutral Good",
    "Chaotic Good",
    "Lawful Neutral",
    "Neutral",
    "Chaotic Neutral",
    "Lawful Evil",
    "Neutral Evil",
    "Chaotic Evil",
    "Unaligned",
)

# Characters know Common plus two more languages from this list.
STANDARD_LANGUAGES: tuple[str, ...] = (
    "Common",
    "Common Sign Language",
    "Draconic",
    "Dwarvish",
    "Elvish",
    "Giant",
    "Gnomish",
    "Goblin",
    "Halfling",
    "Orc",
)
EXTRA_LANGUAGE_COUNT = 2
