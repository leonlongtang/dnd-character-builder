"""Starting equipment: what every class and background option letter grants, and what each pack holds.

Hand-written by Open5e key, then option letter (the option text has OCR breaks, so nothing here parses it).
Item keys are ``srd-2024_*``. An entry with ``key=None`` has no SRD item (a choice item such as "Musical
Instrument of your choice", or something the SRD lacks) and shows by name only. Gold-only options have no items.
"""

from typing import NamedTuple


class Grant(NamedTuple):
    """One line of an option or pack: the item key (``None`` if the SRD has none), its name and quantity."""

    key: str | None
    name: str
    quantity: int = 1


class Option(NamedTuple):
    """What one option letter grants: items plus gold (GP)."""

    gold: int
    items: tuple[Grant, ...] = ()


def _k(slug: str, name: str, quantity: int = 1) -> Grant:
    return Grant(f"srd-2024_{slug}", name, quantity)


def _n(name: str, quantity: int = 1) -> Grant:
    return Grant(None, name, quantity)


BURGLARS_PACK = "srd-2024_burglars-pack"
DUNGEONEERS_PACK = "srd-2024_dungeoneers-pack"
ENTERTAINERS_PACK = "srd-2024_entertainers-pack"
EXPLORERS_PACK = "srd-2024_explorers-pack"
PRIESTS_PACK = "srd-2024_priests-pack"
SCHOLARS_PACK = "srd-2024_scholars-pack"

_PACK = {
    BURGLARS_PACK: "Burglar's Pack",
    DUNGEONEERS_PACK: "Dungeoneer's Pack",
    ENTERTAINERS_PACK: "Entertainer's Pack",
    EXPLORERS_PACK: "Explorer's Pack",
    PRIESTS_PACK: "Priest's Pack",
    SCHOLARS_PACK: "Scholar's Pack",
}


def _pack(key: str) -> Grant:
    return Grant(key, _PACK[key])


# Contents from each pack's SRD description.
PACK_CONTENTS: dict[str, tuple[Grant, ...]] = {
    BURGLARS_PACK: (
        _k("backpack", "Backpack"), _k("ball-bearings", "Ball Bearings"), _k("bell", "Bell"),
        _k("candle", "Candle", 10), _k("crowbar", "Crowbar"), _k("lantern-hooded", "Hooded Lantern"),
        _k("oil", "Oil", 7), _k("rations", "Rations", 5), _k("rope", "Rope"), _k("tinderbox", "Tinderbox"),
        _k("waterskin", "Waterskin"),
    ),
    DUNGEONEERS_PACK: (
        _k("backpack", "Backpack"), _k("caltrops", "Caltrops"), _k("crowbar", "Crowbar"), _k("oil", "Oil", 2),
        _k("rations", "Rations", 10), _k("rope", "Rope"), _k("tinderbox", "Tinderbox"), _k("torch", "Torch", 10),
        _k("waterskin", "Waterskin"),
    ),
    ENTERTAINERS_PACK: (
        _k("backpack", "Backpack"), _k("bedroll", "Bedroll"), _k("bell", "Bell"),
        _k("lantern-bullseye", "Bullseye Lantern"), _k("costume", "Costume", 3), _k("mirror", "Mirror"),
        _k("oil", "Oil", 8), _k("rations", "Rations", 9), _k("tinderbox", "Tinderbox"), _k("waterskin", "Waterskin"),
    ),
    EXPLORERS_PACK: (
        _k("backpack", "Backpack"), _k("bedroll", "Bedroll"), _k("oil", "Oil", 2), _k("rations", "Rations", 10),
        _k("rope", "Rope"), _k("tinderbox", "Tinderbox"), _k("torch", "Torch", 10), _k("waterskin", "Waterskin"),
    ),
    PRIESTS_PACK: (
        _k("backpack", "Backpack"), _k("blanket", "Blanket"), _k("holy-water", "Holy Water"), _k("lamp", "Lamp"),
        _k("rations", "Rations", 7), _k("robe", "Robe"), _k("tinderbox", "Tinderbox"),
    ),
    SCHOLARS_PACK: (
        _k("backpack", "Backpack"), _k("book", "Book"), _k("ink", "Ink"), _k("ink-pen", "Ink Pen"),
        _k("lamp", "Lamp"), _k("oil", "Oil", 10), _k("parchment", "Parchment", 10), _k("tinderbox", "Tinderbox"),
    ),
}

# "20 Arrows" is one SRD item, "Arrows (20)".
_ARROWS = _k("arrows-20", "Arrows (20)")
_QUIVER = _k("quiver", "Quiver")

CLASS_EQUIPMENT: dict[str, dict[str, Option]] = {
    "srd-2024_barbarian": {
        "A": Option(15, (_k("greataxe", "Greataxe"), _k("handaxe", "Handaxe", 4), _pack(EXPLORERS_PACK))),
        "B": Option(75),
    },
    "srd-2024_bard": {
        "A": Option(19, (
            _k("leather-armor", "Leather Armor"), _k("dagger", "Dagger", 2),
            _n("Musical Instrument of your choice"), _pack(ENTERTAINERS_PACK))),
        "B": Option(90),
    },
    "srd-2024_cleric": {
        "A": Option(7, (
            _k("chain-shirt", "Chain Shirt"), _k("shield", "Shield"), _k("mace", "Mace"), _n("Holy Symbol"),
            _pack(PRIESTS_PACK))),
        "B": Option(110),
    },
    "srd-2024_druid": {
        "A": Option(9, (
            _k("leather-armor", "Leather Armor"), _k("shield", "Shield"), _k("sickle", "Sickle"),
            _k("quarterstaff", "Druidic Focus (Quarterstaff)"), _pack(EXPLORERS_PACK),
            _k("herbalism-kit", "Herbalism Kit"))),
        "B": Option(50),
    },
    "srd-2024_fighter": {
        "A": Option(4, (
            _k("chain-mail", "Chain Mail"), _k("greatsword", "Greatsword"), _k("flail", "Flail"),
            _k("javelin", "Javelin", 8), _pack(DUNGEONEERS_PACK))),
        "B": Option(11, (
            _k("studded-leather-armor", "Studded Leather Armor"), _k("scimitar", "Scimitar"),
            _k("shortsword", "Shortsword"), _k("longbow", "Longbow"), _ARROWS, _QUIVER,
            _pack(DUNGEONEERS_PACK))),
        "C": Option(155),
    },
    "srd-2024_monk": {
        "A": Option(11, (
            _k("spear", "Spear"), _k("dagger", "Dagger", 5),
            _n("Artisan's Tools or Musical Instrument (your tool proficiency)"), _pack(EXPLORERS_PACK))),
        "B": Option(50),
    },
    "srd-2024_paladin": {
        "A": Option(9, (
            _k("chain-mail", "Chain Mail"), _k("shield", "Shield"), _k("longsword", "Longsword"),
            _k("javelin", "Javelin", 6), _n("Holy Symbol"), _pack(PRIESTS_PACK))),
        "B": Option(150),
    },
    "srd-2024_ranger": {
        "A": Option(7, (
            _k("studded-leather-armor", "Studded Leather Armor"), _k("scimitar", "Scimitar"),
            _k("shortsword", "Shortsword"), _k("longbow", "Longbow"), _ARROWS, _QUIVER,
            _k("druidic-focus-sprig-of-mistletoe", "Druidic Focus (Sprig of Mistletoe)"),
            _pack(EXPLORERS_PACK))),
        "B": Option(150),
    },
    "srd-2024_rogue": {
        "A": Option(8, (
            _k("leather-armor", "Leather Armor"), _k("dagger", "Dagger", 2), _k("shortsword", "Shortsword"),
            _k("shortbow", "Shortbow"), _ARROWS, _QUIVER, _k("thieves-tools", "Thieves' Tools"),
            _pack(BURGLARS_PACK))),
        "B": Option(100),
    },
    "srd-2024_sorcerer": {
        "A": Option(28, (
            _k("spear", "Spear"), _k("dagger", "Dagger", 2), _n("Arcane Focus (Crystal)"),
            _pack(DUNGEONEERS_PACK))),
        "B": Option(50),
    },
    "srd-2024_warlock": {
        "A": Option(15, (
            _k("leather-armor", "Leather Armor"), _k("sickle", "Sickle"), _k("dagger", "Dagger", 2),
            _n("Arcane Focus (Orb)"), _k("book", "Book (Occult Lore)"), _pack(SCHOLARS_PACK))),
        "B": Option(100),
    },
    "srd-2024_wizard": {
        "A": Option(5, (
            _k("dagger", "Dagger", 2), _k("quarterstaff", "Arcane Focus (Quarterstaff)"), _k("robe", "Robe"),
            _n("Spellbook"), _pack(SCHOLARS_PACK))),
        "B": Option(55),
    },
}

BACKGROUND_EQUIPMENT: dict[str, dict[str, Option]] = {
    "srd-2024_acolyte": {
        "A": Option(8, (
            _k("calligraphers-supplies", "Calligrapher's Supplies"), _k("book", "Book (Prayers)"),
            _n("Holy Symbol"), _k("parchment", "Parchment", 10), _k("robe", "Robe"))),
        "B": Option(50),
    },
    "srd-2024_criminal": {
        "A": Option(16, (
            _k("dagger", "Dagger", 2), _k("thieves-tools", "Thieves' Tools"), _k("crowbar", "Crowbar"),
            _k("pouch", "Pouch", 2), _k("clothes-travelers", "Traveler's Clothes"))),
        "B": Option(50),
    },
    "srd-2024_sage": {
        "A": Option(8, (
            _k("quarterstaff", "Quarterstaff"), _k("calligraphers-supplies", "Calligrapher's Supplies"),
            _k("book", "Book (History)"), _k("parchment", "Parchment", 8), _k("robe", "Robe"))),
        "B": Option(50),
    },
    "srd-2024_soldier": {
        "A": Option(14, (
            _k("spear", "Spear"), _k("shortbow", "Shortbow"), _ARROWS,
            _n("Gaming Set (same as your tool proficiency)"), _k("healers-kit", "Healer's Kit"), _QUIVER,
            _k("clothes-travelers", "Traveler's Clothes"))),
        "B": Option(50),
    },
}


def class_option(class_key: str, letter: str | None) -> Option | None:
    return CLASS_EQUIPMENT.get(class_key, {}).get(letter) if letter else None


def background_option(background_key: str, letter: str | None) -> Option | None:
    return BACKGROUND_EQUIPMENT.get(background_key, {}).get(letter) if letter else None


# Armor and shield item keys (all of them in SRD 2024 that a starting option can grant). ``derive`` needs only these.
ARMOR_KEYS = frozenset(
    f"srd-2024_{slug}" for slug in (
        "padded-armor", "leather-armor", "studded-leather-armor", "hide-armor", "chain-shirt", "scale-mail",
        "breastplate", "half-plate-armor", "ring-mail", "chain-mail", "splint-armor", "plate-armor", "shield",
    )
)


def _armor_only(table: dict[str, dict[str, Option]]) -> dict[str, dict[str, tuple[str, ...]]]:
    return {
        owner: {letter: tuple(g.key for g in opt.items if g.key in ARMOR_KEYS) for letter, opt in options.items()}
        for owner, options in table.items()
    }


# The armor part of the table above, per class or background and option letter. AC reads these, so it can't drift.
CLASS_EQUIPMENT_ARMOR = _armor_only(CLASS_EQUIPMENT)
BACKGROUND_EQUIPMENT_ARMOR = _armor_only(BACKGROUND_EQUIPMENT)


def armor_keys(class_key: str, class_option_letter: str | None, background_key: str,
               background_option_letter: str | None) -> list[str]:
    """Armor and shield item keys the chosen options grant."""
    keys: list[str] = []
    if class_option_letter:
        keys += CLASS_EQUIPMENT_ARMOR.get(class_key, {}).get(class_option_letter, ())
    if background_option_letter:
        keys += BACKGROUND_EQUIPMENT_ARMOR.get(background_key, {}).get(background_option_letter, ())
    return keys
