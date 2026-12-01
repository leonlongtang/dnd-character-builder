"""Hand-written level-1 class options (2024 SRD 5.2), keyed by class name (``RefClass.name``)."""

DIVINE_ORDERS = ("protector", "thaumaturge")
PRIMAL_ORDERS = ("magician", "warden")

# Class name -> class option kind picked at level 1.
DIVINE_ORDER_CLASS = "Cleric"
PRIMAL_ORDER_CLASS = "Druid"
FIGHTING_STYLE_CLASSES = ("Fighter",)

# Rogue picks this many proficient skills (or Thieves' Tools) for Expertise at level 1.
EXPERTISE_AT_LEVEL_1: dict[str, int] = {"Rogue": 2}
EXPERTISE_EXTRA = ("Thieves' Tools",)

# Warlock: Eldritch Invocations known at level 1, picked from a name list (shown as text on the sheet).
INVOCATIONS_AT_LEVEL_1: dict[str, int] = {"Warlock": 1}
INVOCATION_NAMES = (
    "Agonizing Blast",
    "Armor of Shadows",
    "Ascendant Step",
    "Devil's Sight",
    "Devouring Blade",
    "Eldritch Mind",
    "Eldritch Smite",
    "Eldritch Spear",
    "Fiendish Vigor",
    "Gaze of Two Minds",
    "Gift of the Depths",
    "Gift of the Protectors",
    "Investment of the Chain Master",
    "Lessons of the First Ones",
    "Lifedrinker",
    "Mask of Many Faces",
    "Master of Myriad Forms",
    "Misty Visions",
    "One with Shadows",
    "Otherworldly Leap",
    "Pact of the Blade",
    "Pact of the Chain",
    "Pact of the Tome",
    "Repelling Blast",
    "Thirsting Blade",
    "Visions of Distant Realms",
    "Whispers of the Grave",
    "Witch Sight",
)

# Wizard: level-1 spells copied into the spellbook.
SPELLBOOK_AT_LEVEL_1: dict[str, int] = {"Wizard": 6}
SPELLBOOK_CLASS = "Wizard"

# Magic Initiate: spell list classes (2 cantrips + 1 level-1 spell from the list).
MAGIC_INITIATE_FEAT = "Magic Initiate"
MAGIC_INITIATE_LISTS = ("srd-2024_cleric", "srd-2024_druid", "srd-2024_wizard")
MAGIC_INITIATE_CANTRIPS = 2
SPELLCASTING_ABILITIES = ("int", "wis", "cha")

# Skilled: 3 skills or tools.
SKILLED_FEAT = "Skilled"
SKILLED_COUNT = 3
TOOL_NAMES = (
    "Alchemist's Supplies", "Brewer's Supplies", "Calligrapher's Supplies", "Carpenter's Tools",
    "Cartographer's Tools", "Cobbler's Tools", "Cook's Utensils", "Glassblower's Tools", "Jeweler's Tools",
    "Leatherworker's Tools", "Mason's Tools", "Painter's Supplies", "Potter's Tools", "Smith's Tools",
    "Tinker's Tools", "Weaver's Tools", "Woodcarver's Tools", "Disguise Kit", "Forgery Kit",
    "Dice Set", "Dragonchess Set", "Playing Card Set", "Three-Dragon Ante Set", "Gaming Set",
    "Herbalism Kit", "Navigator's Tools", "Poisoner's Kit", "Thieves' Tools", "Musical Instrument",
    "Bagpipes", "Drum", "Dulcimer", "Flute", "Horn", "Lute", "Lyre", "Pan Flute", "Shawm", "Viol",
)

# ---- Levels 2-20. Counts are cumulative totals at a level; a level-up picks only the increase.
SUBCLASS_LEVEL = 3
BOON_LEVEL = 19
ASI_CAP = 20
BOON_CAP = 30
GRAPPLER_FEAT = "Grappler"
GRAPPLER_ABILITIES = ("str", "dex")

# Extra Expertise picks (count at that level) after level 1. Rogue also has EXPERTISE_AT_LEVEL_1.
EXPERTISE_AT_LEVEL: dict[str, dict[int, int]] = {"Rogue": {6: 2}, "Bard": {2: 2, 9: 2}, "Ranger": {2: 1}}

# Fighting Style feat picked at this level (Fighter takes it at level 1). Stored in class_options.other.
FIGHTING_STYLE_AT_LEVEL: dict[str, int] = {"Paladin": 2, "Ranger": 2}
OTHER_FIGHTING_STYLE = "fighting_style"
OTHER_SPELLBOOK = "spellbook"  # comma-separated spell keys added to a Wizard's spellbook

# Total Eldritch Invocations / Metamagic options known from this level on.
INVOCATIONS_BY_LEVEL: dict[str, dict[int, int]] = {"Warlock": {1: 1, 2: 3, 5: 5, 7: 6, 9: 7, 12: 8, 15: 9, 18: 10}}
METAMAGIC_BY_LEVEL: dict[str, dict[int, int]] = {"Sorcerer": {2: 2, 10: 4, 17: 6}}
METAMAGIC_NAMES = (
    "Careful Spell", "Distant Spell", "Empowered Spell", "Extended Spell", "Heightened Spell",
    "Quickened Spell", "Seeking Spell", "Subtle Spell", "Transmuted Spell", "Twinned Spell",
)

# Wizard spellbook gains this many spells per level.
SPELLBOOK_PER_LEVEL: dict[str, int] = {"Wizard": 2}


def total_at(table: dict[int, int], level: int) -> int:
    """Value of a step table at ``level`` (the entry with the highest key at or below it)."""
    return next((v for k, v in sorted(table.items(), reverse=True) if k <= level), 0)


# Ability scores.
STANDARD_ARRAY = (15, 14, 13, 12, 10, 8)
POINT_BUY_BUDGET = 27
POINT_BUY_COST = {8: 0, 9: 1, 10: 2, 11: 3, 12: 4, 13: 5, 14: 7, 15: 9}
SCORE_CAP = 20
