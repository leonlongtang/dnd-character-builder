"""Armor and shield granted by each starting-equipment option.

Keyed by the Open5e class or background key, then the option letter. Values are armor item keys
(``srd-2024_*``). Options not listed grant no armor.
"""

CHAIN_MAIL = "srd-2024_chain-mail"
CHAIN_SHIRT = "srd-2024_chain-shirt"
LEATHER = "srd-2024_leather-armor"
STUDDED_LEATHER = "srd-2024_studded-leather-armor"
SHIELD = "srd-2024_shield"

CLASS_EQUIPMENT_ARMOR: dict[str, dict[str, tuple[str, ...]]] = {
    "srd-2024_bard": {"A": (LEATHER,)},
    "srd-2024_cleric": {"A": (CHAIN_SHIRT, SHIELD)},
    "srd-2024_druid": {"A": (LEATHER, SHIELD)},
    "srd-2024_fighter": {"A": (CHAIN_MAIL,), "B": (STUDDED_LEATHER,)},
    "srd-2024_paladin": {"A": (CHAIN_MAIL, SHIELD)},
    "srd-2024_ranger": {"A": (STUDDED_LEATHER,)},
    "srd-2024_rogue": {"A": (LEATHER,)},
    "srd-2024_warlock": {"A": (LEATHER,)},
}

# No SRD 2024 background starts with armor or a shield.
BACKGROUND_EQUIPMENT_ARMOR: dict[str, dict[str, tuple[str, ...]]] = {}


def armor_keys(class_key: str, class_option: str | None, background_key: str, background_option: str | None) -> list[str]:
    keys: list[str] = []
    if class_option:
        keys += CLASS_EQUIPMENT_ARMOR.get(class_key, {}).get(class_option, ())
    if background_option:
        keys += BACKGROUND_EQUIPMENT_ARMOR.get(background_key, {}).get(background_option, ())
    return keys
