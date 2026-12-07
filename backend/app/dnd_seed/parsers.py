"""Pure parsers: raw Open5e v2 JSON (``document__key=srd-2024``) -> rules contract models.

No database, no network. Every parser takes one raw record (a ``dict``) and returns a model from
``app.services.rules.contracts``. When the record does not look the way we expect, a parser raises
``ParseError`` naming the record key and the field. It never returns partial data.
"""

from __future__ import annotations

import functools
import re
from collections.abc import Callable
from typing import Any, TypeVar

from pydantic import ValidationError

from app.services.rules.tables.class_options import SUBCLASS_LEVEL

from app.services.rules.contracts import (
    CountRow,
    EquipmentOption,
    ArmorStats,
    FeatureText,
    ItemProperty,
    RefArmor,
    RefBackground,
    RefClass,
    RefFeat,
    RefItem,
    RefSpecies,
    RefSpellDetail,
    SkillChoice,
    SpellSlotRow,
    WeaponStats,
)

KEY_PREFIX = "srd-2024_"
LEGACY_PREFIX = "srd_"  # 2014 SRD class keys

SKILLS = [
    "Acrobatics",
    "Animal Handling",
    "Arcana",
    "Athletics",
    "Deception",
    "History",
    "Insight",
    "Intimidation",
    "Investigation",
    "Medicine",
    "Nature",
    "Perception",
    "Performance",
    "Persuasion",
    "Religion",
    "Sleight of Hand",
    "Stealth",
    "Survival",
]
_SKILL_BY_SQUASHED = {re.sub(r"\s+", "", s).lower(): s for s in SKILLS}

ABILITIES = {
    "strength": "str",
    "dexterity": "dex",
    "constitution": "con",
    "intelligence": "int",
    "wisdom": "wis",
    "charisma": "cha",
}

_ORDINALS = {"1st": 1, "2nd": 2, "3rd": 3, "4th": 4, "5th": 5, "6th": 6, "7th": 7, "8th": 8, "9th": 9}
_FEAT_TYPES = {
    "Origin": "origin",
    "General": "general",
    "Fighting Style": "fighting_style",
    "Epic Boon": "epic_boon",
}
_CASTER_TYPES = {"FULL", "HALF", "PACT"}


class ParseError(ValueError):
    """Raised when a record does not match the expected Open5e format."""

    def __init__(self, record: str, field: str, message: str):
        self.record = record
        self.field = field
        self.message = message
        super().__init__(f"{record}: {field}: {message}")


F = TypeVar("F", bound=Callable[..., Any])


def _guarded(fn: F) -> F:
    """Turn stray KeyError/TypeError/validation errors into ParseError with the record key."""

    @functools.wraps(fn)
    def wrapper(record: dict, *args: Any, **kwargs: Any):
        key = record.get("key", "<no key>") if isinstance(record, dict) else "<not a dict>"
        try:
            return fn(record, *args, **kwargs)
        except ParseError:
            raise
        except KeyError as e:
            raise ParseError(key, str(e.args[0]), "missing field") from e
        except ValidationError as e:
            first = e.errors()[0]
            loc = ".".join(str(p) for p in first["loc"]) or "<model>"
            raise ParseError(key, loc, first["msg"]) from e
        except (TypeError, AttributeError, ValueError) as e:
            raise ParseError(key, "<record>", f"unexpected shape ({e})") from e

    return wrapper  # type: ignore[return-value]


# ---------------------------------------------------------------- text helpers


def _skill(record: str, field: str, name: str) -> str:
    squashed = re.sub(r"\s+", "", name).lower()
    if squashed not in _SKILL_BY_SQUASHED:
        raise ParseError(record, field, f"unknown skill {name!r}")
    return _SKILL_BY_SQUASHED[squashed]


def _ability(record: str, field: str, name: str) -> str:
    try:
        return ABILITIES[name.strip().lower()]
    except KeyError:
        raise ParseError(record, field, f"unknown ability {name!r}") from None


def _table_row(record: str, desc: str, label: str) -> str:
    """Value of a ``|Label|Value|`` markdown table row."""
    for line in desc.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and cells[0].lower() == label.lower():
            return cells[1]
    raise ParseError(record, f"core traits: {label}", "table row not found")


def _parse_options(record: str, field: str, text: str) -> list[EquipmentOption]:
    """``Choose A or B: (A) ...; or (B) ...`` -> [{letter, text}], raw text kept."""
    text = text.replace("*", "")
    parts = re.split(r"\(([A-Z])\)\s*", text)
    # parts: [preamble, letter, text, letter, text, ...]
    if len(parts) < 5 or not re.search(r"(?i)choose", parts[0]):
        raise ParseError(record, field, f"expected 'Choose A or B: (A) ...; or (B) ...', got {text!r}")
    options = []
    for letter, body in zip(parts[1::2], parts[2::2]):
        body = re.sub(r"[;,\s]*(?:or\s*)?$", "", body.strip()).strip()
        body = re.sub(r"[;,\s]+or$", "", body).strip()
        if not body:
            raise ParseError(record, field, f"empty option ({letter})")
        options.append(EquipmentOption(letter=letter, text=body))
    expected = [chr(ord("A") + i) for i in range(len(options))]
    if [o.letter for o in options] != expected:
        raise ParseError(record, field, f"option letters {[o.letter for o in options]} are not {expected}")
    return options


def _parse_skill_choice(record: str, text: str) -> SkillChoice:
    field = "core traits: Skill Proficiencies"
    m = re.fullmatch(r"Choose any (\d+) skills?", text.strip())
    if m:
        return SkillChoice(count=int(m.group(1)), options=list(SKILLS))
    m = re.fullmatch(r"Choose (\d+):\s*(.+)", text.strip())
    if not m:
        raise ParseError(record, field, f"expected 'Choose N: a, b, or c', got {text!r}")
    names = [n.strip() for n in re.split(r",\s*(?:or\s+)?|\s+or\s+", m.group(2)) if n.strip()]
    options = [_skill(record, field, n) for n in names]
    if len(set(options)) != len(options) or len(options) < int(m.group(1)):
        raise ParseError(record, field, f"bad option list {options}")
    return SkillChoice(count=int(m.group(1)), options=options)


def _slug(name: str) -> str:
    name = re.sub(r"\(.*?\)", "", name)
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def _int_cell(record: str, field: str, value: Any) -> int:
    try:
        return int(str(value).strip())
    except ValueError:
        raise ParseError(record, field, f"expected a whole number, got {value!r}") from None


def _level_values(record: str, feature: dict) -> dict[int, int]:
    """``data_for_class_table`` -> {level: int}. Dedupe repeats, error on conflicting repeats."""
    field = f"features[{feature['key']}].data_for_class_table"
    out: dict[int, int] = {}
    for row in feature["data_for_class_table"]:
        level = row["level"]
        if not isinstance(level, int) or not 1 <= level <= 20:
            raise ParseError(record, field, f"bad level {level!r}")
        value = _int_cell(record, field, row["column_value"])
        if out.setdefault(level, value) != value:
            raise ParseError(record, field, f"level {level} has conflicting values")
    if not out:
        raise ParseError(record, field, "no rows")
    return dict(sorted(out.items()))


def _count_rows(values: dict[int, int]) -> list[CountRow]:
    return [CountRow(level=lv, count=n) for lv, n in values.items()]


# ---------------------------------------------------------------- classes


def _class_features(record: dict) -> list[FeatureText]:
    out: list[FeatureText] = []
    for f in record["features"]:
        if f["feature_type"] != "CLASS_LEVEL_FEATURE":
            continue
        gained = f.get("gained_at") or []
        if not gained:
            out.append(FeatureText(name=f["name"], text=f["desc"]))
            continue
        seen = set()
        for g in gained:
            detail = g.get("detail")
            if (g["level"], detail) in seen:
                continue
            seen.add((g["level"], detail))
            text = f"({detail}) {f['desc']}" if detail else f["desc"]
            out.append(FeatureText(name=f["name"], text=text, level=g["level"]))
    out.sort(key=lambda x: (x.level or 0, x.name))
    return out


def _spell_slot_rows(key: str, record: dict) -> list[SpellSlotRow]:
    by_level: dict[int, list[int]] = {}

    def put(char_level: int, spell_level: int, count: int) -> None:
        row = by_level.setdefault(char_level, [0] * 9)
        row[spell_level - 1] = count

    for f in record["features"]:
        if f["feature_type"] == "SPELL_SLOTS":
            if f["name"] not in _ORDINALS:
                raise ParseError(key, f"features[{f['key']}].name", f"expected 1st..9th, got {f['name']!r}")
            for lv, n in _level_values(key, f).items():
                put(lv, _ORDINALS[f["name"]], n)
    # Pact Magic: a slot count plus one slot level, both per character level.
    feats = {f["name"]: f for f in record["features"] if f["feature_type"] == "CLASS_TABLE_DATA"}
    if "Spell Slots" in feats and "Slot Level" in feats:
        counts = _level_values(key, feats["Spell Slots"])
        levels = {}
        for row in feats["Slot Level"]["data_for_class_table"]:
            name = str(row["column_value"]).strip()
            if name not in _ORDINALS:
                raise ParseError(key, "features[Slot Level]", f"expected 1st..5th, got {name!r}")
            if levels.setdefault(row["level"], _ORDINALS[name]) != _ORDINALS[name]:
                raise ParseError(key, "features[Slot Level]", f"level {row['level']} has conflicting values")
        for lv, n in counts.items():
            if lv not in levels:
                raise ParseError(key, "features[Slot Level]", f"no slot level for level {lv}")
            put(lv, levels[lv], n)
    rows = []
    for lv in sorted(by_level):
        slots = by_level[lv]
        while slots and slots[-1] == 0:
            slots.pop()
        if slots:
            rows.append(SpellSlotRow(level=lv, slots=slots))
    return rows


def _spellcasting_ability(key: str, record: dict) -> str:
    for f in record["features"]:
        if f["name"] in ("Spellcasting", "Pact Magic"):
            m = re.search(r"\*\*Spellcasting Ability\.\*\*\s*(\w+)\s+is\b", f["desc"])
            if not m:
                raise ParseError(key, f"features[{f['key']}].desc", "spellcasting ability sentence not found")
            return _ability(key, f"features[{f['key']}].desc", m.group(1))
    raise ParseError(key, "features", "caster class has no Spellcasting or Pact Magic feature")


@_guarded
def parse_class(record: dict) -> RefClass:
    """Parse a base class or a subclass (``subclass_of`` set)."""
    key = record["key"]
    parent = (record.get("subclass_of") or {}).get("key")
    hit_dice = record.get("hit_dice")
    hit_die = None
    if hit_dice:
        m = re.fullmatch(r"D(\d+)", hit_dice)
        if not m:
            raise ParseError(key, "hit_dice", f"expected 'D6' style, got {hit_dice!r}")
        hit_die = int(m.group(1))
    saves = [_ability(key, "saving_throws", s["name"]) for s in record["saving_throws"]]
    features = _class_features(record)
    desc = (record.get("desc") or "").strip() or None

    if parent:
        return RefClass(
            key=key, name=record["name"], subclass_of=parent, hit_die=hit_die, saves=saves,
            features=features, desc=desc,
        )

    if hit_die is None:
        raise ParseError(key, "hit_dice", "missing for a base class")
    if len(saves) != 2:
        raise ParseError(key, "saving_throws", f"expected 2 saving throws, got {len(saves)}")

    core = [f for f in record["features"] if f["feature_type"] == "CORE_TRAITS_TABLE"]
    if len(core) != 1:
        raise ParseError(key, "features", f"expected one CORE_TRAITS_TABLE feature, got {len(core)}")
    core_desc = core[0]["desc"]
    skill_choice = _parse_skill_choice(key, _table_row(key, core_desc, "Skill Proficiencies"))
    equipment = _parse_options(
        key, "core traits: Starting Equipment", _table_row(key, core_desc, "Starting Equipment")
    )

    asi = [f for f in record["features"] if f["key"].endswith("_ability-score-improvement")]
    if len(asi) != 1 or not asi[0].get("gained_at"):
        raise ParseError(key, "features", "Ability Score Improvement feature with gained_at not found")
    feat_levels = sorted({g["level"] for g in asi[0]["gained_at"]})

    tables = {f["name"]: f for f in record["features"] if f["feature_type"] == "CLASS_TABLE_DATA"}
    caster = record.get("caster_type")
    cantrips: list[CountRow] = []
    prepared: list[CountRow] = []
    slots: list[SpellSlotRow] = []
    ability = None
    if caster in _CASTER_TYPES:
        ability = _spellcasting_ability(key, record)
        prepared = _count_rows(_level_values(key, _require_table(key, tables, "Prepared Spells")))
        if "Cantrips" in tables:
            cantrips = _count_rows(_level_values(key, tables["Cantrips"]))
        slots = _spell_slot_rows(key, record)
        if not slots:
            raise ParseError(key, "features", "caster class has no spell slot rows")
    return RefClass(
        key=key,
        name=record["name"],
        hit_die=hit_die,
        saves=saves,
        skill_choice=skill_choice,
        equipment_options=equipment,
        spellcasting_ability=ability,
        cantrips=cantrips,
        prepared_spells=prepared,
        spell_slots=slots,
        features=features,
        feat_levels=feat_levels,
        desc=desc,
    )


@_guarded
def parse_legacy_subclass(record: dict) -> RefClass | None:
    """A 2014 subclass of an SRD class, attached to the matching 2024 class. None if not wanted.

    2024 rules: every subclass starts at level 3, so features listed below 3 move to 3.
    SRD 2014 subclasses are skipped, because their 2024 reprints replace them, and so are
    records with no features (nothing to pick).
    """
    parent = (record.get("subclass_of") or {}).get("key") or ""
    doc = record.get("document") or {}
    if not parent.startswith(LEGACY_PREFIX) or doc.get("key") == "srd-2014":
        return None
    sub = parse_class({**record, "subclass_of": {"key": KEY_PREFIX + parent.removeprefix(LEGACY_PREFIX)}})
    if not sub.features:
        return None
    features = [f.model_copy(update={"level": max(f.level, SUBCLASS_LEVEL)}) if f.level else f for f in sub.features]
    features.sort(key=lambda f: (f.level or 0, f.name))
    return sub.model_copy(update={"features": features, "source": doc.get("display_name") or doc.get("name")})


def _require_table(key: str, tables: dict, name: str) -> dict:
    if name not in tables:
        raise ParseError(key, "features", f"CLASS_TABLE_DATA feature {name!r} not found")
    return tables[name]


# ---------------------------------------------------------------- species


@_guarded
def parse_species(record: dict) -> RefSpecies:
    key = record["key"]
    size = speed = None
    traits = []
    for t in record["traits"]:
        if t["type"] == "SIZE":
            m = re.match(r"(Tiny|Small|Medium|Large|Huge|Gargantuan)\b", t["desc"])
            if not m:
                raise ParseError(key, "traits[Size]", f"unrecognised size {t['desc']!r}")
            size = m.group(1)
        elif t["type"] == "SPEED":
            m = re.match(r"(\d+) feet", t["desc"])
            if not m:
                raise ParseError(key, "traits[Speed]", f"unrecognised speed {t['desc']!r}")
            speed = int(m.group(1))
        else:
            traits.append(FeatureText(name=t["name"], text=t["desc"]))
    if size is None:
        raise ParseError(key, "traits", "no SIZE trait")
    if speed is None:
        raise ParseError(key, "traits", "no SPEED trait")
    return RefSpecies(key=key, name=record["name"], size=size, speed=speed, traits=traits)


# ---------------------------------------------------------------- backgrounds


def _split_list(text: str) -> list[str]:
    return [p.strip() for p in re.split(r",\s*(?:and\s+)?|\s+and\s+", text) if p.strip()]


@_guarded
def parse_background(record: dict) -> RefBackground:
    key = record["key"]
    by_type: dict[str, dict] = {}
    for b in record["benefits"]:
        if b["type"] in by_type:
            raise ParseError(key, f"benefits[{b['type']}]", "duplicate benefit type")
        by_type[b["type"]] = b
    for needed in ("ability_score", "feat", "skill_proficiency", "equipment"):
        if needed not in by_type:
            raise ParseError(key, f"benefits[{needed}]", "benefit not found")

    abilities = [_ability(key, "benefits[ability_score]", a) for a in _split_list(by_type["ability_score"]["desc"])]
    if len(abilities) != 3 or len(set(abilities)) != 3:
        raise ParseError(key, "benefits[ability_score]", f"expected 3 distinct abilities, got {abilities}")

    feat = by_type["feat"]
    refs = feat["crossreferences"]["to"]
    if refs:
        feat_key = refs[0]["url"].rstrip("/").rsplit("/", 1)[-1]
    else:
        feat_key = KEY_PREFIX + _slug(feat["desc"])
    if feat_key == KEY_PREFIX:
        raise ParseError(key, "benefits[feat]", f"cannot derive feat key from {feat['desc']!r}")

    skills = [_skill(key, "benefits[skill_proficiency]", s) for s in _split_list(by_type["skill_proficiency"]["desc"])]
    if not skills:
        raise ParseError(key, "benefits[skill_proficiency]", "no skills")

    tool = by_type.get("tool_proficiency", {}).get("desc")
    equipment = _parse_options(key, "benefits[equipment]", by_type["equipment"]["desc"])
    return RefBackground(
        key=key,
        name=record["name"],
        abilities=abilities,
        origin_feat=feat_key,
        skills=skills,
        tool=tool,
        equipment_options=equipment,
    )


# ---------------------------------------------------------------- feats, spells, items


@_guarded
def parse_feat(record: dict) -> RefFeat:
    key = record["key"]
    if record["type"] not in _FEAT_TYPES:
        raise ParseError(key, "type", f"unknown feat type {record['type']!r}")
    parts = [record.get("desc") or ""] + [b["desc"] for b in record.get("benefits", [])]
    return RefFeat(
        key=key,
        name=record["name"],
        type=_FEAT_TYPES[record["type"]],
        text="\n".join(p for p in parts if p),
    )


@_guarded
def parse_spell(record: dict) -> RefSpellDetail:
    key = record["key"]
    school = record["school"]
    name = school.get("name") or school["key"].capitalize()
    return RefSpellDetail(
        key=key,
        name=record["name"],
        level=record["level"],
        school=name,
        class_keys=sorted(c["key"] for c in record["classes"]),
        desc=record.get("desc") or None,
        higher_level=record.get("higher_level") or None,
        casting_time=record.get("casting_time") or None,
        range_text=record.get("range_text") or None,
        verbal=bool(record.get("verbal")),
        somatic=bool(record.get("somatic")),
        material=bool(record.get("material")),
        material_specified=record.get("material_specified") or None,
        duration=record.get("duration") or None,
        concentration=bool(record.get("concentration")),
        ritual=bool(record.get("ritual")),
    )


@_guarded
def parse_armor(record: dict) -> RefArmor | None:
    """Armor and shields from ``items/``; ``None`` for items that are not armor."""
    armor = record.get("armor")
    if not armor:
        return None
    return RefArmor(
        key=record["key"],
        name=record["name"],
        ac_base=armor["ac_base"],
        ac_add_dexmod=bool(armor["ac_add_dexmod"]),
        ac_cap_dexmod=armor["ac_cap_dexmod"],
        is_shield=record["key"].removeprefix(KEY_PREFIX) == "shield",
    )


_RANGE_RE = re.compile(r"Range\s+(\d+)\s*/\s*(\d+)")


def _weapon_stats(key: str, weapon: dict) -> WeaponStats:
    props = [
        ItemProperty(
            name=p["property"]["name"],
            type=p["property"].get("type"),
            desc=p["property"].get("desc") or "",
            detail=p.get("detail"),
        )
        for p in weapon["properties"]
    ]
    kind = "simple" if weapon["is_simple"] else "martial" if weapon["is_martial"] else None
    if kind is None:
        raise ParseError(key, "weapon", "neither simple nor martial")
    normal = long = None
    for p in props:
        m = _RANGE_RE.search(p.detail or "")
        if m:
            normal, long = int(m.group(1)), int(m.group(2))
            break
    return WeaponStats(
        damage_dice=weapon["damage_dice"],
        damage_type=weapon["damage_type"]["name"],
        kind=kind,
        range_normal=normal,
        range_long=long,
        properties=props,
    )


@_guarded
def parse_item(record: dict) -> RefItem:
    """Any item from ``items/``, with optional weapon and armor parts."""
    key = record["key"]
    armor = record.get("armor")
    weapon = record.get("weapon")
    return RefItem(
        key=key,
        name=record["name"],
        desc=record.get("desc") or "",
        category=record["category"]["key"],
        cost_gp=float(record["cost"] or 0),
        weight_lb=float(record["weight"] or 0),
        weapon=_weapon_stats(key, weapon) if weapon else None,
        armor=ArmorStats(
            ac_base=armor["ac_base"],
            ac_add_dexmod=bool(armor["ac_add_dexmod"]),
            ac_cap_dexmod=armor["ac_cap_dexmod"],
            is_shield=key.removeprefix(KEY_PREFIX) == "shield",
        )
        if armor
        else None,
    )
