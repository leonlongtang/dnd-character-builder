"""``derive_sheet``: pure computation of a level-1 character sheet (no DB access)."""

from __future__ import annotations

from dataclasses import dataclass, field

from app.services.rules.contracts import (
    Ability,
    CharacterChoices,
    FeatureText,
    RefArmor,
    RefBackground,
    RefClass,
    RefFeat,
    RefSpecies,
    RefSpell,
    RuleError,
    SaveEntry,
    Sheet,
    SkillEntry,
    SpellSaveInfo,
)
from app.services.rules.tables import class_options as T
from app.services.rules.tables.equipment import armor_keys
from app.services.rules.tables.species import (
    HUMAN_RESOURCEFUL,
    HUMAN_SKILLFUL,
    HUMAN_VERSATILE,
    SPECIES_OPTIONS,
)

ABILITIES: tuple[Ability, ...] = ("str", "dex", "con", "int", "wis", "cha")

SKILL_ABILITY: dict[str, Ability] = {
    "Acrobatics": "dex", "Animal Handling": "wis", "Arcana": "int", "Athletics": "str",
    "Deception": "cha", "History": "int", "Insight": "wis", "Intimidation": "cha",
    "Investigation": "int", "Medicine": "wis", "Nature": "int", "Perception": "wis",
    "Performance": "cha", "Persuasion": "cha", "Religion": "int", "Sleight of Hand": "dex",
    "Stealth": "dex", "Survival": "wis",
}


class MissingRef(Exception):
    """A key the character refers to is absent from the reference data."""

    def __init__(self, path: str, key: str):
        self.error = RuleError(path=path, code="missing_ref", message=f"Unknown reference key '{key}'.")
        super().__init__(self.error.message)


@dataclass
class Ref:
    """Lookup over parsed reference models. Build in memory for tests; the service loads it from the DB."""

    species: dict[str, RefSpecies] = field(default_factory=dict)
    classes: dict[str, RefClass] = field(default_factory=dict)
    backgrounds: dict[str, RefBackground] = field(default_factory=dict)
    feats: dict[str, RefFeat] = field(default_factory=dict)
    spells: dict[str, RefSpell] = field(default_factory=dict)
    armor: dict[str, RefArmor] = field(default_factory=dict)

    def get(self, kind: str, key: str, path: str):
        try:
            return getattr(self, kind)[key]
        except KeyError:
            raise MissingRef(path, key) from None


# 2024 Monk Unarmored Movement: (monk level, bonus feet). Barbarian Fast Movement: +10 ft from level 5.
MONK_MOVEMENT = ((18, 30), (14, 25), (10, 20), (6, 15), (2, 10))
BARBARIAN_FAST_MOVEMENT_LEVEL = 5


def _mod(score: int) -> int:
    return (score - 10) // 2


def derive_sheet(character: CharacterChoices, ref: Ref) -> Sheet:
    cls = ref.get("classes", character.class_key, "class_key")
    bg = ref.get("backgrounds", character.background_key, "background_key")
    species = ref.get("species", character.species_key, "species_key")
    ch = character.level_1_choices

    # scores
    scores: dict[Ability, int] = {
        a: min(20, character.base_scores.get(a, 10) + character.background_bonus.get(a, 0)) for a in ABILITIES
    }
    levels = character.levels
    level = 1 + len(levels)
    for lv in levels:
        cap = T.BOON_CAP if lv.boon else T.ASI_CAP
        for ab, v in (lv.asi or {}).items():
            scores[ab] = min(cap, scores[ab] + v)
    mods = {a: _mod(s) for a, s in scores.items()}
    prof = 2 + (level - 1) // 4
    sub_key = character.subclass_key or next((lv.subclass for lv in levels if lv.subclass), None)
    sub = ref.get("classes", sub_key, "subclass_key") if sub_key else None

    # feats
    feat_keys: list[tuple[str, str]] = []
    if bg.origin_feat:
        feat_keys.append(("background_key", bg.origin_feat))
    sc = character.species_choices
    if species.name == "Human" and sc.origin_feat:
        feat_keys.append(("species_choices.origin_feat", sc.origin_feat))
    if ch.fighting_style:
        feat_keys.append(("level_1_choices.fighting_style", ch.fighting_style))
    for i, lv in enumerate(levels):
        for fld, k in (("feat", lv.feat), ("boon", lv.boon), ("fighting_style", lv.class_options.other.get(T.OTHER_FIGHTING_STYLE))):
            if k:
                feat_keys.append((f"levels[{i}].{'class_options.other.' if fld == 'fighting_style' else ''}{fld}", k))
    feats = [ref.get("feats", k, p) for p, k in feat_keys]
    feat_names = [f.name for f in feats]

    # proficiencies
    skill_names: set[str] = set(ch.skills) | set(bg.skills)
    if sc.skill:
        skill_names.add(sc.skill)
    tools: list[str] = [bg.tool] if bg.tool else []
    if "Skilled" in feat_names:
        for item in ch.origin_feat_choices.skills_or_tools:
            if item in SKILL_ABILITY:
                skill_names.add(item)
            elif item not in tools:
                tools.append(item)
    expertise = set(ch.class_options.expertise)
    for lv in levels:
        expertise |= set(lv.class_options.expertise)
    skills = [
        SkillEntry(
            name=n, ability=a,
            bonus=mods[a] + (prof if n in skill_names else 0) + (prof if n in skill_names and n in expertise else 0),
            proficient=n in skill_names, expertise=n in skill_names and n in expertise,
        )
        for n, a in SKILL_ABILITY.items()
    ]
    saves = [
        SaveEntry(ability=a, bonus=mods[a] + (prof if a in cls.saves else 0), proficient=a in cls.saves)
        for a in ABILITIES
    ]
    perception = next(s for s in skills if s.name == "Perception").bonus

    # hp
    if cls.hit_die is None:
        raise MissingRef("class_key", character.class_key)
    hp_bonus = (level if species.name == "Dwarf" else 0) + (2 * level if "Tough" in feat_names else 0)
    per_level = max(1, cls.hit_die // 2 + 1 + mods["con"])
    max_hp = max(1, cls.hit_die + mods["con"] + hp_bonus) + per_level * len(levels)

    # features / feats text
    features = [f for f in cls.features if (f.level or 1) <= level]
    if sub is not None:
        features += [f for f in sub.features if (f.level or T.SUBCLASS_LEVEL) <= level]
    for label, field_ in (("Eldritch Invocations", "invocations"), ("Metamagic", "metamagic")):
        picked = list(getattr(ch.class_options, field_))
        for lv in levels:
            picked += getattr(lv.class_options, field_)
        if picked:
            features.append(FeatureText(name=label, text=", ".join(picked)))
    features += [FeatureText(name=t.name, text=t.text, level=t.level) for t in species.traits]
    features += _species_features(species, character)
    features += [FeatureText(name=f.name, text=f.text) for f in feats]

    # spells
    def names(keys: list[str], field_: str) -> list[str]:
        return [ref.get("spells", k, f"level_1_choices.{field_}").name for k in keys]

    cantrip_keys, prepared_keys, book_keys = class_spell_keys(character)
    cantrips = names(cantrip_keys, "cantrips")
    prepared = names(prepared_keys, "prepared_spells")
    spellbook = names(book_keys, "spellbook")
    best = max((r.level for r in cls.spell_slots if r.level <= level), default=None)
    row = next((r for r in cls.spell_slots if r.level == best), None)
    slots = list(row.slots) if row else []
    spellcasting = None
    if cls.spellcasting_ability:
        m = mods[cls.spellcasting_ability]
        spellcasting = SpellSaveInfo(ability=cls.spellcasting_ability, save_dc=8 + prof + m, attack_bonus=prof + m)

    # equipment
    equipment: list[str] = []
    for kind, source, letter, path in (
        ("class", cls, ch.class_equipment, "level_1_choices.class_equipment"),
        ("background", bg, ch.background_equipment, "level_1_choices.background_equipment"),
    ):
        if letter is None:
            continue
        opt = next((o for o in source.equipment_options if o.letter == letter), None)
        if opt is None:
            raise MissingRef(path, letter)
        equipment.append(opt.text)

    body, shield = _worn_armor(character, ref)
    ac = _armor_class(cls, body, shield, mods, feat_names)
    speed = _speed(cls, species, character, level, body, shield)

    return Sheet(
        name=character.name,
        level=level,
        scores=scores,
        modifiers=mods,
        proficiency_bonus=prof,
        initiative=mods["dex"] + (prof if "Alert" in feat_names else 0),
        passive_perception=10 + perception,
        max_hp=max_hp,
        current_hp=max(0, max_hp - character.hp_lost),
        ac=ac,
        speed=speed,
        saves=saves,
        skills=skills,
        tools=tools,
        feats=feat_names,
        features=features,
        spell_slots=slots,
        cantrips=cantrips,
        prepared=prepared,
        spellbook=spellbook,
        spellcasting=spellcasting,
        has_spells=bool(
            cantrip_keys or prepared_keys or book_keys or magic_initiate_spell_keys(character)
            or species_spell_keys(species.name, character, level)
        ),
        equipment=equipment,
    )


def class_spell_keys(character: CharacterChoices) -> tuple[list[str], list[str], list[str]]:
    """(cantrips, prepared, spellbook) spell keys from level-1 choices and every level-up."""
    ch = character.level_1_choices
    cantrips, prepared, book = list(ch.cantrips), list(ch.prepared_spells), list(ch.spellbook)
    for lv in character.levels:
        cantrips += lv.new_cantrips
        prepared += lv.new_spells
        book += [k for k in lv.class_options.other.get(T.OTHER_SPELLBOOK, "").split(",") if k]
    return cantrips, prepared, book


def magic_initiate_spell_keys(character: CharacterChoices) -> list[str]:
    """Spells stored with the background's origin feat choices (a Human's Versatile feat stores none)."""
    oc = character.level_1_choices.origin_feat_choices
    return [*oc.cantrips, *([oc.spell] if oc.spell else [])]


def species_spell_keys(species_name: str, character: CharacterChoices, level: int) -> list[str]:
    """Species-granted spell keys unlocked at ``level``."""
    if species_name not in SPECIES_OPTIONS:
        return []
    field_, options = SPECIES_OPTIONS[species_name]
    opt = options.get(getattr(character.species_choices, field_) or "")
    return [k for k, unlock in opt.spell_keys if unlock <= level] if opt else []


def _species_features(species: RefSpecies, character: CharacterChoices) -> list[FeatureText]:
    sc = character.species_choices
    out: list[FeatureText] = []
    if species.name in SPECIES_OPTIONS:
        field_, options = SPECIES_OPTIONS[species.name]
        choice = getattr(sc, field_)
        if choice is not None:
            opt = options.get(choice)
            if opt is None:
                raise MissingRef(f"species_choices.{field_}", choice)
            text = opt.text + (f" Spells: {', '.join(opt.spells)}." if opt.spells else "")
            out.append(FeatureText(name=opt.name, text=text))
    elif species.name == "Human":
        out.append(FeatureText(name="Resourceful", text=HUMAN_RESOURCEFUL))
        out.append(FeatureText(name="Skillful", text=HUMAN_SKILLFUL))
        out.append(FeatureText(name="Versatile", text=HUMAN_VERSATILE))
        if sc.size:
            out.append(FeatureText(name="Size", text=sc.size))
    return out


def _worn_armor(character: CharacterChoices, ref: Ref) -> tuple[RefArmor | None, RefArmor | None]:
    """(body armor, shield) from the starting equipment choices."""
    ch = character.level_1_choices
    items = []
    for source_keys, path in (
        (armor_keys(character.class_key, ch.class_equipment, character.background_key, None),
         "level_1_choices.class_equipment"),
        (armor_keys(character.class_key, None, character.background_key, ch.background_equipment),
         "level_1_choices.background_equipment"),
    ):
        items += [ref.get("armor", k, path) for k in source_keys]
    body = next((i for i in items if not i.is_shield), None)
    shield = next((i for i in items if i.is_shield), None)
    return body, shield


def _armor_class(
    cls: RefClass, body: RefArmor | None, shield: RefArmor | None, mods: dict[Ability, int], feat_names: list[str]
) -> int:
    dex = mods["dex"]
    if body is not None:
        ac = body.ac_base
        if body.ac_add_dexmod:
            ac += min(dex, body.ac_cap_dexmod) if body.ac_cap_dexmod is not None else dex
        if "Defense" in feat_names:
            ac += 1
    else:
        ac = 10 + dex
        if cls.name == "Barbarian":
            ac += mods["con"]
        elif cls.name == "Monk" and shield is None:
            ac += mods["wis"]
    if shield is not None:
        ac += shield.ac_base
    return ac


def _speed(
    cls: RefClass, species: RefSpecies, character: CharacterChoices, level: int,
    body: RefArmor | None, shield: RefArmor | None,
) -> int:
    """Walking speed in feet: species base, Wood Elf lineage, Monk and Barbarian class bonuses."""
    speed = species.speed or 30
    if species.name == "Elf" and character.species_choices.lineage == "wood_elf":
        speed += 5
    if cls.name == "Monk" and body is None and shield is None:
        speed += next((ft for lv, ft in MONK_MOVEMENT if level >= lv), 0)
    # Heavy armor is the only kind that adds no Dex to AC.
    heavy = body is not None and not body.ac_add_dexmod
    if cls.name == "Barbarian" and level >= BARBARIAN_FAST_MOVEMENT_LEVEL and not heavy:
        speed += 10
    return speed
