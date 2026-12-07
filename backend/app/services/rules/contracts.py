"""Pydantic contracts for the 2024 rules service (plan: docs/plans/rules-2024.md).

Field validation only, no rules logic. Four groups:

* ``Ref*``: reference data parsed from Open5e v2 (seed writes ``model_dump``, rules read ``model_validate``).
* Choices: what a player picks and what a character stores.
* ``Draft*``: the same choice shapes with every field optional (wizard state).
* Results: ``Sheet``, ``RuleError``, ``PendingChoices``.

Keys are Open5e keys stored as-is (``srd-2024_wizard``). Ability keys are ``str``, ``dex``, ``con``,
``int``, ``wis``, ``cha``.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Ability = Literal["str", "dex", "con", "int", "wis", "cha"]
FeatType = Literal["origin", "general", "fighting_style", "epic_boon"]
AbilityMethod = Literal["standard_array", "point_buy"]


class _Model(BaseModel):
    model_config = ConfigDict(extra="forbid")


# ---------------------------------------------------------------- reference shapes


class EquipmentOption(_Model):
    """One starting-equipment option as printed in the source text.

    Example: ``{"letter": "A", "text": "Chain Mail, Shield, 15 GP"}``
    """

    letter: str
    text: str


class SkillChoice(_Model):
    """Pick ``count`` skills from ``options``.

    Example: ``{"count": 2, "options": ["Athletics", "Insight"]}``
    """

    count: int = Field(ge=0)
    options: list[str]


class RefSpecies(_Model):
    """Parsed species.

    Example: ``{"key": "srd-2024_elf", "name": "Elf", "size": "Medium", "speed": 30,
    "traits": [{"name": "Darkvision", "text": "60 feet."}]}``
    """

    key: str
    name: str
    size: str | None = None
    speed: int | None = None
    traits: list["FeatureText"] = Field(default_factory=list)


class FeatureText(_Model):
    """A named feature or trait shown as text, optionally tied to a level.

    Example: ``{"name": "Second Wind", "level": 1, "text": "Regain 1d10 + level HP."}``
    """

    name: str
    text: str = ""
    level: int | None = Field(default=None, ge=1, le=20)


class SpellSlotRow(_Model):
    """Slots at one character level, indexed by spell level 1..9 (index 0 is level 1).

    Example: ``{"level": 3, "slots": [4, 2]}``
    """

    level: int = Field(ge=1, le=20)
    slots: list[int] = Field(default_factory=list, max_length=9)


class CountRow(_Model):
    """A per-level count (cantrips known, prepared spells, ...).

    Example: ``{"level": 1, "count": 3}``
    """

    level: int = Field(ge=1, le=20)
    count: int = Field(ge=0)


class RefClass(_Model):
    """Parsed class or subclass (``subclass_of`` is set for subclasses).

    Example: ``{"key": "srd-2024_wizard", "name": "Wizard", "hit_die": 6, "saves": ["int", "wis"],
    "skill_choice": {"count": 2, "options": ["Arcana", "History"]},
    "equipment_options": [{"letter": "A", "text": "Quarterstaff, 5 GP"}],
    "cantrips": [{"level": 1, "count": 3}], "prepared_spells": [{"level": 1, "count": 4}],
    "spell_slots": [{"level": 1, "slots": [2]}], "spellcasting_ability": "int",
    "features": [{"name": "Spellcasting", "level": 1, "text": "..."}], "feat_levels": [4, 8, 12, 16],
    "subclass_of": null}``
    """

    key: str
    name: str
    subclass_of: str | None = None
    hit_die: int | None = None
    saves: list[Ability] = Field(default_factory=list)
    skill_choice: SkillChoice | None = None
    equipment_options: list[EquipmentOption] = Field(default_factory=list)
    spellcasting_ability: Ability | None = None
    cantrips: list[CountRow] = Field(default_factory=list)
    prepared_spells: list[CountRow] = Field(default_factory=list)
    spell_slots: list[SpellSlotRow] = Field(default_factory=list)
    features: list[FeatureText] = Field(default_factory=list)
    feat_levels: list[int] = Field(default_factory=list)
    desc: str | None = None
    # Book a converted 2014 subclass comes from ("Tome of Heroes"); null for the 2024 SRD.
    source: str | None = None


class RefBackground(_Model):
    """Parsed background.

    Example: ``{"key": "srd-2024_soldier", "name": "Soldier", "abilities": ["str", "dex", "con"],
    "origin_feat": "srd-2024_savage-attacker", "skills": ["Athletics", "Intimidation"],
    "tool": "Gaming Set", "equipment_options": [{"letter": "A", "text": "Spear, 14 GP"}]}``
    """

    key: str
    name: str
    abilities: list[Ability] = Field(min_length=3, max_length=3)
    origin_feat: str | None = None
    skills: list[str] = Field(default_factory=list)
    tool: str | None = None
    equipment_options: list[EquipmentOption] = Field(default_factory=list)


class RefFeat(_Model):
    """Parsed feat.

    Example: ``{"key": "srd-2024_alert", "name": "Alert", "type": "origin", "text": "Add proficiency to initiative."}``
    """

    key: str
    name: str
    type: FeatType
    text: str = ""


class RefSpell(_Model):
    """Parsed spell (class spell lists are built from ``class_keys``).

    Example: ``{"key": "srd-2024_fireball", "name": "Fireball", "level": 3, "school": "Evocation",
    "class_keys": ["srd-2024_wizard", "srd-2024_sorcerer"]}``
    """

    key: str
    name: str
    level: int = Field(ge=0, le=9)
    school: str | None = None
    class_keys: list[str] = Field(default_factory=list)


class RefSpellDetail(RefSpell):
    """Full spell card as seeded into ``ref_spells.data``; ``RefSpell`` is its slim subset.

    Example: ``{"key": "srd-2024_fireball", "name": "Fireball", "level": 3, "school": "Evocation",
    "class_keys": [], "desc": "...", "casting_time": "action", "range_text": "150 feet", "verbal": true,
    "somatic": true, "material": true, "material_specified": "a ball of bat guano and sulfur",
    "duration": "instantaneous", "concentration": false, "ritual": false}``
    """

    desc: str | None = None
    higher_level: str | None = None
    casting_time: str | None = None
    range_text: str | None = None
    verbal: bool = False
    somatic: bool = False
    material: bool = False
    material_specified: str | None = None
    duration: str | None = None
    concentration: bool = False
    ritual: bool = False

    def slim(self) -> RefSpell:
        return RefSpell(key=self.key, name=self.name, level=self.level, school=self.school, class_keys=self.class_keys)


def spell_from_row(data: dict) -> RefSpell:
    """Slim spell from a ``ref_spells`` row, old slim or new detail shape."""
    return RefSpellDetail.model_validate(data).slim()


class RefArmor(_Model):
    """Parsed armor from ``items/`` (structured AC fields).

    Example: ``{"key": "srd-2024_chain-shirt", "name": "Chain Shirt", "ac_base": 13,
    "ac_add_dexmod": true, "ac_cap_dexmod": 2, "is_shield": false}``
    """

    key: str
    name: str
    ac_base: int
    ac_add_dexmod: bool = False
    ac_cap_dexmod: int | None = None
    is_shield: bool = False


class ItemProperty(_Model):
    """A weapon property with its rules text. ``type`` is ``"Mastery"`` for mastery properties, else ``None``.

    Example: ``{"name": "Ammunition", "type": null, "desc": "...", "detail": "Range 80/320; Arrow"}``
    """

    name: str
    type: str | None = None
    desc: str = ""
    detail: str | None = None


class WeaponStats(_Model):
    """Weapon part of an item. ``range_normal``/``range_long`` (feet) are set for Ammunition and Thrown weapons."""

    damage_dice: str
    damage_type: str
    kind: Literal["simple", "martial"]
    range_normal: int | None = None
    range_long: int | None = None
    properties: list[ItemProperty] = Field(default_factory=list)


class ArmorStats(_Model):
    """Armor part of an item (shields included)."""

    ac_base: int
    ac_add_dexmod: bool = False
    ac_cap_dexmod: int | None = None
    is_shield: bool = False


class RefItem(_Model):
    """Any ``srd-2024`` item from ``items/``, stored in ``ref_items.data``.

    Example: ``{"key": "srd-2024_greatsword", "name": "Greatsword", "desc": "A greatsword.", "category": "weapon",
    "cost_gp": 50.0, "weight_lb": 6.0, "weapon": {...}, "armor": null}``
    """

    key: str
    name: str
    desc: str = ""
    category: str
    cost_gp: float = 0
    weight_lb: float = 0
    weapon: WeaponStats | None = None
    armor: ArmorStats | None = None

    def as_armor(self) -> RefArmor | None:
        """The rules view of an armor item; ``None`` when the item has no armor part."""
        if self.armor is None:
            return None
        return RefArmor(key=self.key, name=self.name, **self.armor.model_dump())


class EquipmentItem(_Model):
    """One row of a character's starting equipment. The reference fields are ``None`` when the SRD has no item.

    Example: ``{"name": "Greatsword", "quantity": 1, "source": "class", "pack": null, "key": "srd-2024_greatsword",
    "desc": "...", "category": "weapon", "cost_gp": 50.0, "weight_lb": 6.0, "weapon": {...}, "armor": null}``
    """

    name: str
    quantity: int = Field(ge=1)
    source: Literal["class", "background"]
    pack: str | None = None
    key: str | None = None
    desc: str | None = None
    category: str | None = None
    cost_gp: float | None = None
    weight_lb: float | None = None
    weapon: WeaponStats | None = None
    armor: ArmorStats | None = None


class Equipment(_Model):
    """``GET /characters/{id}/equipment``: starting gold and items.

    Example: ``{"gold": 4, "items": [{"name": "Chain Mail", "quantity": 1, "source": "class", ...}]}``
    """

    gold: int = Field(ge=0)
    items: list[EquipmentItem]


def armor_from_row(data: dict) -> RefArmor | None:
    """``RefArmor`` for a ``ref_items.data`` row, or ``None`` if the row is not armor.

    Rows seeded by ``parse_item`` carry an ``armor`` part. Rows seeded before that change are flat ``RefArmor``
    records (they have ``ac_base``); they stay readable until the next reseed rewrites them.
    """
    if data.get("armor"):
        return RefItem.model_validate(data).as_armor()
    if "ac_base" in data:
        return RefArmor.model_validate(data)
    return None


# ---------------------------------------------------------------- choices


class SpeciesChoices(_Model):
    """Species sub-choices (lineage, ancestry, size, skill, feat). Unused fields stay null.

    Example: ``{"lineage": "high_elf", "skill": "Perception", "origin_feat": "srd-2024_alert"}``
    """

    lineage: str | None = None
    ancestry: str | None = None
    legacy: str | None = None
    size: str | None = None
    skill: str | None = None
    origin_feat: str | None = None
    spellcasting_ability: Ability | None = None


class OriginFeatChoices(_Model):
    """Sub-choices for the background's origin feat (Magic Initiate, Skilled).

    Example: ``{"spell_list": "srd-2024_wizard", "cantrips": ["srd-2024_light", "srd-2024_mage-hand"],
    "spell": "srd-2024_shield", "spellcasting_ability": "int", "skills_or_tools": []}``
    """

    spell_list: str | None = None
    cantrips: list[str] = Field(default_factory=list)
    spell: str | None = None
    spellcasting_ability: Ability | None = None
    skills_or_tools: list[str] = Field(default_factory=list)


class ClassOptions(_Model):
    """Class-specific picks, shown as text where the rules service does not model them.

    Example: ``{"divine_order": "protector", "primal_order": null, "expertise": ["Stealth", "Arcana"],
    "invocations": [], "metamagic": [], "weapon_masteries": []}``
    """

    divine_order: str | None = None
    primal_order: str | None = None
    expertise: list[str] = Field(default_factory=list)
    invocations: list[str] = Field(default_factory=list)
    metamagic: list[str] = Field(default_factory=list)
    weapon_masteries: list[str] = Field(default_factory=list)
    other: dict[str, str] = Field(default_factory=dict)


class Level1Choices(_Model):
    """Everything picked at level 1.

    Example: ``{"skills": ["Arcana", "History"], "origin_feat_choices": {}, "fighting_style": null,
    "class_options": {}, "cantrips": ["srd-2024_light"], "prepared_spells": ["srd-2024_shield"],
    "spellbook": ["srd-2024_shield"], "class_equipment": "A", "background_equipment": "B"}``
    """

    skills: list[str] = Field(default_factory=list)
    origin_feat_choices: OriginFeatChoices = Field(default_factory=OriginFeatChoices)
    fighting_style: str | None = None
    class_options: ClassOptions = Field(default_factory=ClassOptions)
    cantrips: list[str] = Field(default_factory=list)
    prepared_spells: list[str] = Field(default_factory=list)
    spellbook: list[str] = Field(default_factory=list)
    class_equipment: str | None = None
    background_equipment: str | None = None


class LevelChoices(_Model):
    """One level-up entry (levels 2..N).

    Example: ``{"level": 4, "subclass": null, "asi": {"str": 2}, "feat": null, "boon": null,
    "new_cantrips": [], "new_spells": ["srd-2024_fireball"], "class_options": {}}``
    """

    level: int = Field(ge=2, le=20)
    subclass: str | None = None
    asi: dict[Ability, int] | None = None
    feat: str | None = None
    boon: str | None = None
    new_cantrips: list[str] = Field(default_factory=list)
    new_spells: list[str] = Field(default_factory=list)
    class_options: ClassOptions = Field(default_factory=ClassOptions)


class Details(_Model):
    """Character details.

    Example: ``{"alignment": "Neutral Good", "languages": ["Common", "Elvish", "Dwarvish"], "concept": "Exiled scholar"}``
    """

    alignment: str | None = None
    languages: list[str] = Field(default_factory=list)
    concept: str | None = None


class CharacterChoices(_Model):
    """Everything a character stores (mirrors the plan's ``characters`` table). ``level`` = 1 + len(levels).

    Example: ``{"name": "Aria", "class_key": "srd-2024_wizard", "subclass_key": null,
    "background_key": "srd-2024_sage", "species_key": "srd-2024_elf", "species_choices": {},
    "ability_method": "standard_array",
    "base_scores": {"str": 8, "dex": 14, "con": 13, "int": 15, "wis": 12, "cha": 10},
    "background_bonus": {"int": 2, "con": 1}, "level_1_choices": {}, "levels": [], "details": {},
    "hp_lost": 0}``
    """

    name: str
    class_key: str
    subclass_key: str | None = None
    background_key: str
    species_key: str
    species_choices: SpeciesChoices = Field(default_factory=SpeciesChoices)
    ability_method: AbilityMethod
    base_scores: dict[Ability, int]
    background_bonus: dict[Ability, int] = Field(default_factory=dict)
    level_1_choices: Level1Choices = Field(default_factory=Level1Choices)
    levels: list[LevelChoices] = Field(default_factory=list)
    details: Details = Field(default_factory=Details)
    hp_lost: int = Field(default=0, ge=0)


# ---------------------------------------------------------------- drafts (all optional)


class DraftSpeciesChoices(SpeciesChoices):
    """Draft ``SpeciesChoices`` (already all optional).

    Example: ``{"lineage": "high_elf"}``
    """


class DraftOriginFeatChoices(OriginFeatChoices):
    """Draft ``OriginFeatChoices`` (already all optional).

    Example: ``{"spell_list": "srd-2024_wizard"}``
    """


class DraftClassOptions(ClassOptions):
    """Draft ``ClassOptions`` (already all optional).

    Example: ``{"divine_order": "protector"}``
    """


class DraftLevel1Choices(_Model):
    """``Level1Choices`` with every field optional.

    Example: ``{"skills": ["Arcana"]}``
    """

    skills: list[str] | None = None
    origin_feat_choices: DraftOriginFeatChoices | None = None
    fighting_style: str | None = None
    class_options: DraftClassOptions | None = None
    cantrips: list[str] | None = None
    prepared_spells: list[str] | None = None
    spellbook: list[str] | None = None
    class_equipment: str | None = None
    background_equipment: str | None = None


class DraftLevelChoices(_Model):
    """``LevelChoices`` with every field optional.

    Example: ``{"level": 2, "new_spells": ["srd-2024_shield"]}``
    """

    level: int | None = Field(default=None, ge=2, le=20)
    subclass: str | None = None
    asi: dict[Ability, int] | None = None
    feat: str | None = None
    boon: str | None = None
    new_cantrips: list[str] | None = None
    new_spells: list[str] | None = None
    class_options: DraftClassOptions | None = None


class DraftDetails(Details):
    """Draft ``Details`` (already all optional).

    Example: ``{"concept": "Exiled scholar"}``
    """


class DraftChoices(_Model):
    """``CharacterChoices`` with every field optional, for wizard drafts and preview.

    Example: ``{"class_key": "srd-2024_wizard", "level_1_choices": {"skills": ["Arcana"]}}``
    """

    name: str | None = None
    class_key: str | None = None
    subclass_key: str | None = None
    background_key: str | None = None
    species_key: str | None = None
    species_choices: DraftSpeciesChoices | None = None
    ability_method: AbilityMethod | None = None
    base_scores: dict[Ability, int] | None = None
    background_bonus: dict[Ability, int] | None = None
    level_1_choices: DraftLevel1Choices | None = None
    levels: list[DraftLevelChoices] | None = None
    details: DraftDetails | None = None
    hp_lost: int | None = Field(default=None, ge=0)


# ---------------------------------------------------------------- results


class SkillEntry(_Model):
    """One skill line on the sheet.

    Example: ``{"name": "Arcana", "ability": "int", "bonus": 5, "proficient": true, "expertise": false}``
    """

    name: str
    ability: Ability
    bonus: int
    proficient: bool = False
    expertise: bool = False


class SaveEntry(_Model):
    """One saving throw line.

    Example: ``{"ability": "int", "bonus": 5, "proficient": true}``
    """

    ability: Ability
    bonus: int
    proficient: bool = False


class SpellSaveInfo(_Model):
    """Spellcasting numbers.

    Example: ``{"ability": "int", "save_dc": 13, "attack_bonus": 5}``
    """

    ability: Ability
    save_dc: int
    attack_bonus: int


class Sheet(_Model):
    """Derived character sheet (never stored).

    Example: ``{"name": "Aria", "level": 1, "scores": {"int": 17}, "modifiers": {"int": 3},
    "proficiency_bonus": 2, "initiative": 2, "passive_perception": 11, "max_hp": 8, "current_hp": 8,
    "ac": 12, "speed": 30, "saves": [], "skills": [], "tools": [], "feats": [], "features": [], "spell_slots": [2],
    "cantrips": [], "prepared": [], "spellbook": [], "spellcasting": null, "has_spells": false, "equipment": ["Quarterstaff"]}``
    """

    name: str
    level: int = Field(ge=1, le=20)
    scores: dict[Ability, int]
    modifiers: dict[Ability, int]
    proficiency_bonus: int
    initiative: int
    passive_perception: int
    max_hp: int
    current_hp: int
    ac: int
    speed: int  # walking speed in feet
    saves: list[SaveEntry] = Field(default_factory=list)
    skills: list[SkillEntry] = Field(default_factory=list)
    tools: list[str] = Field(default_factory=list)
    feats: list[str] = Field(default_factory=list)
    features: list[FeatureText] = Field(default_factory=list)
    spell_slots: list[int] = Field(default_factory=list)
    cantrips: list[str] = Field(default_factory=list)
    prepared: list[str] = Field(default_factory=list)
    spellbook: list[str] = Field(default_factory=list)
    spellcasting: SpellSaveInfo | None = None
    has_spells: bool = False  # any spell from class, Magic Initiate or species
    equipment: list[str] = Field(default_factory=list)


SpellSource = Literal["class", "magic_initiate", "species"]


class SpellEntry(_Model):
    """One spell a character can cast, merged across sources. Reference fields are null without a usable row.

    Example: ``{"key": "srd-2024_shield", "name": "Shield", "level": 1, "school": "Abjuration",
    "sources": ["class", "magic_initiate"], "prepared": true, "desc": "...", "casting_time": "reaction"}``
    """

    key: str
    name: str | None = None
    level: int | None = None
    school: str | None = None
    sources: list[SpellSource]
    prepared: bool
    desc: str | None = None
    higher_level: str | None = None
    casting_time: str | None = None
    range_text: str | None = None
    verbal: bool | None = None
    somatic: bool | None = None
    material: bool | None = None
    material_specified: str | None = None
    duration: str | None = None
    concentration: bool | None = None
    ritual: bool | None = None


class SpellsPage(_Model):
    """``GET /characters/{id}/spells``: header numbers from the derived sheet plus every spell.

    Example: ``{"spellcasting": {"ability": "int", "save_dc": 13, "attack_bonus": 5}, "slots": [2],
    "spells": [{"key": "srd-2024_light", "name": "Light", "sources": ["class"], "prepared": true, ...}]}``
    """

    spellcasting: SpellSaveInfo | None = None
    slots: list[int] = Field(default_factory=list)
    spells: list[SpellEntry] = Field(default_factory=list)


class RuleError(_Model):
    """A rule violation pointing at the step that caused it.

    Example: ``{"path": "levels[2].asi", "code": "asi_total", "message": "ASI must add up to 2."}``
    """

    path: str
    code: str
    message: str


class PendingChoices(_Model):
    """What the next level asks for (rendered by the level-up screen).

    Example: ``{"next_level": 4, "hp_gain": 6, "needs_subclass": false, "asi_or_feat": true,
    "boon": false, "new_cantrips": 0, "new_spells": 2, "max_spell_level": 2, "class_options": ["expertise"]}``
    """

    next_level: int | None = Field(default=None, ge=2, le=20)
    hp_gain: int = 0
    needs_subclass: bool = False
    asi_or_feat: bool = False
    boon: bool = False
    new_cantrips: int = 0
    new_spells: int = 0
    max_spell_level: int = 0
    class_options: list[str] = Field(default_factory=list)


FeatureText.model_rebuild()
RefSpecies.model_rebuild()
