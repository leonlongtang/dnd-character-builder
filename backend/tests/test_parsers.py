"""Seed parsers on saved Open5e srd-2024 JSON. No DB, no network."""

import copy
import json
from pathlib import Path

import pytest

from app.dnd_seed import parsers
from app.dnd_seed.parsers import ParseError

FIXTURES = Path(__file__).parent / "fixtures" / "open5e"


def load(name: str) -> list[dict]:
    return json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))["results"]


def by_key(records: list[dict], key: str) -> dict:
    return next(r for r in records if r["key"] == key)


CLASSES = load("classes")
BASE = [c for c in CLASSES if not c["subclass_of"]]
SUBS = [c for c in CLASSES if c["subclass_of"]]


@pytest.fixture(scope="module")
def parsed_classes():
    return {c["key"]: parsers.parse_class(c) for c in CLASSES}


# ---------------------------------------------------------------- every fixture parses


def test_fixture_coverage():
    assert len(BASE) == 12
    assert SUBS
    assert len(load("species")) == 9
    assert len(load("backgrounds")) == 4


def test_all_classes_parse(parsed_classes):
    assert len(parsed_classes) == len(CLASSES)
    for ref in parsed_classes.values():
        if ref.subclass_of is None:
            assert ref.hit_die in (6, 8, 10, 12)
            assert len(ref.saves) == 2
            assert ref.skill_choice and ref.skill_choice.count >= 2
            assert len(ref.equipment_options) >= 2
            assert ref.feat_levels[:1] == [4]
        else:
            assert ref.subclass_of.startswith("srd-2024_")


def test_all_species_parse():
    for rec in load("species"):
        ref = parsers.parse_species(rec)
        assert ref.size in ("Small", "Medium")
        assert ref.speed in (30, 35)
        assert ref.traits
    goliath = parsers.parse_species(by_key(load("species"), "srd-2024_goliath"))
    assert goliath.speed == 35


def test_all_backgrounds_feats_spells_items_parse():
    for rec in load("backgrounds"):
        assert parsers.parse_background(rec).origin_feat
    feats = [parsers.parse_feat(r) for r in load("feats")]
    assert {f.type for f in feats} == {"origin", "general", "fighting_style", "epic_boon"}
    for rec in load("spells"):
        assert parsers.parse_spell(rec).class_keys
    armors = [a for a in map(parsers.parse_armor, load("items")) if a]
    assert armors


# ---------------------------------------------------------------- facts from the issue


def test_wizard_skill_choice_spells_insight_correctly(parsed_classes):
    wiz = parsed_classes["srd-2024_wizard"]
    assert wiz.skill_choice.count == 2
    assert wiz.skill_choice.options == [
        "Arcana", "History", "Insight", "Investigation", "Medicine", "Nature", "Religion",
    ]  # fmt: skip
    assert "In sight" not in wiz.skill_choice.options


def test_other_source_typos_in_skills_are_normalized(parsed_classes):
    druid = parsed_classes["srd-2024_druid"]  # source says "Na ture"
    assert "Nature" in druid.skill_choice.options
    assert len(druid.skill_choice.options) == 8


def test_bard_may_pick_any_skill(parsed_classes):
    bard = parsed_classes["srd-2024_bard"]
    assert bard.skill_choice.count == 3
    assert len(bard.skill_choice.options) == 18


def test_fighter_has_equipment_options_a_b_c(parsed_classes):
    fighter = parsed_classes["srd-2024_fighter"]
    assert [o.letter for o in fighter.equipment_options] == ["A", "B", "C"]
    assert fighter.equipment_options[0].text.startswith("Chain Mail")
    assert fighter.equipment_options[2].text == "155 GP"


def test_wizard_equipment_options_keep_raw_text(parsed_classes):
    a, b = parsed_classes["srd-2024_wizard"].equipment_options
    assert (a.letter, b.letter) == ("A", "B")
    assert a.text.startswith("2 Daggers") and a.text.endswith("5 GP")
    assert b.text == "55 GP"


def test_wizard_cantrips_and_prepared_at_level_1(parsed_classes):
    wiz = parsed_classes["srd-2024_wizard"]
    assert {r.level: r.count for r in wiz.cantrips}[1] == 3
    assert {r.level: r.count for r in wiz.prepared_spells}[1] == 4
    assert wiz.spellcasting_ability == "int"
    assert wiz.hit_die == 6 and wiz.saves == ["int", "wis"]


def test_class_tables_are_deduped_and_sorted(parsed_classes):
    for ref in parsed_classes.values():
        for rows in (ref.cantrips, ref.prepared_spells, ref.spell_slots):
            levels = [r.level for r in rows]
            assert levels == sorted(set(levels))
    assert len(parsed_classes["srd-2024_wizard"].cantrips) == 20


def test_spell_slots(parsed_classes):
    slots = {r.level: r.slots for r in parsed_classes["srd-2024_wizard"].spell_slots}
    assert slots[1] == [2]
    assert slots[3] == [4, 2]
    assert slots[20][8] == 1 and len(slots[20]) == 9
    # half casters cast from level 1 in the 2024 rules
    assert {r.level: r.slots for r in parsed_classes["srd-2024_paladin"].spell_slots}[1] == [2]
    # non-casters have none
    assert parsed_classes["srd-2024_fighter"].spell_slots == []


def test_warlock_pact_slots(parsed_classes):
    slots = {r.level: r.slots for r in parsed_classes["srd-2024_warlock"].spell_slots}
    assert slots[1] == [1]
    assert slots[5] == [0, 0, 2]


def test_feat_levels_and_features(parsed_classes):
    assert parsed_classes["srd-2024_wizard"].feat_levels == [4, 8, 12, 16]
    assert parsed_classes["srd-2024_fighter"].feat_levels == [4, 6, 8, 12, 14, 16]
    assert parsed_classes["srd-2024_rogue"].feat_levels == [4, 8, 10, 12, 16]
    feats = parsed_classes["srd-2024_fighter"].features
    assert any(f.name == "Action Surge" and f.level == 2 for f in feats)
    assert [f.level or 0 for f in feats] == sorted(f.level or 0 for f in feats)


def test_subclass_links_to_parent(parsed_classes):
    champ = parsed_classes["srd-2024_champion"]
    assert champ.subclass_of == "srd-2024_fighter"
    assert champ.skill_choice is None and champ.features


def test_acolyte_background():
    acolyte = parsers.parse_background(by_key(load("backgrounds"), "srd-2024_acolyte"))
    assert acolyte.abilities == ["int", "wis", "cha"]
    assert acolyte.origin_feat == "srd-2024_magic-initiate"
    assert acolyte.skills == ["Insight", "Religion"]
    assert acolyte.tool == "Calligrapher's Supplies"
    assert [o.letter for o in acolyte.equipment_options] == ["A", "B"]
    assert acolyte.equipment_options[1].text == "50 GP"


def test_background_feat_key_without_crossreference():
    soldier = parsers.parse_background(by_key(load("backgrounds"), "srd-2024_soldier"))
    assert soldier.origin_feat == "srd-2024_savage-attacker"


def test_spell_detail_fields():
    fb = parsers.parse_spell(by_key(load("spells"), "srd-2024_fireball"))
    assert fb.desc.startswith("A bright streak") and fb.higher_level.startswith("The damage increases")
    assert (fb.casting_time, fb.range_text, fb.duration) == ("action", "150 feet", "instantaneous")
    assert (fb.verbal, fb.somatic, fb.material) == (True, True, True)
    assert fb.material_specified == "a ball of bat guano and sulfur"
    assert not fb.concentration and not fb.ritual
    dm = parsers.parse_spell(by_key(load("spells"), "srd-2024_detect-magic"))
    assert dm.concentration and dm.ritual


def test_spell_and_armor_fields():
    fireball = parsers.parse_spell(by_key(load("spells"), "srd-2024_fireball"))
    assert fireball.level == 3 and fireball.school == "Evocation"
    assert "srd-2024_wizard" in fireball.class_keys
    items = load("items")
    chain = parsers.parse_armor(by_key(items, "srd-2024_chain-mail"))
    assert (chain.ac_base, chain.ac_add_dexmod, chain.ac_cap_dexmod, chain.is_shield) == (16, False, None, False)
    shirt = parsers.parse_armor(by_key(items, "srd-2024_chain-shirt"))
    assert (shirt.ac_add_dexmod, shirt.ac_cap_dexmod) == (True, 2)
    assert parsers.parse_armor(by_key(items, "srd-2024_shield")).is_shield
    assert parsers.parse_armor(by_key(items, "srd-2024_longsword")) is None


# ---------------------------------------------------------------- loud failures


def _wizard() -> dict:
    return copy.deepcopy(by_key(CLASSES, "srd-2024_wizard"))


def _core(rec: dict) -> dict:
    return next(f for f in rec["features"] if f["feature_type"] == "CORE_TRAITS_TABLE")


def test_malformed_skill_text_raises_with_record_key():
    rec = _wizard()
    core = _core(rec)
    core["desc"] = core["desc"].replace("Choose 2:", "Pick two:")
    with pytest.raises(ParseError) as e:
        parsers.parse_class(rec)
    assert e.value.record == "srd-2024_wizard"
    assert "srd-2024_wizard" in str(e.value) and "Skill Proficiencies" in str(e.value)


def test_unknown_skill_raises():
    rec = _wizard()
    core = _core(rec)
    core["desc"] = core["desc"].replace("Medicine", "Juggling")
    with pytest.raises(ParseError, match="Juggling"):
        parsers.parse_class(rec)


def test_malformed_equipment_raises():
    rec = _wizard()
    core = _core(rec)
    core["desc"] = core["desc"].replace("(B)", "[B]")
    with pytest.raises(ParseError, match="srd-2024_wizard.*Starting Equipment"):
        parsers.parse_class(rec)


def test_bad_hit_dice_raises():
    rec = _wizard()
    rec["hit_dice"] = "six"
    with pytest.raises(ParseError, match="hit_dice"):
        parsers.parse_class(rec)


def test_missing_field_raises_parse_error_not_key_error():
    rec = _wizard()
    del rec["saving_throws"]
    with pytest.raises(ParseError, match="srd-2024_wizard.*saving_throws"):
        parsers.parse_class(rec)


def test_conflicting_table_rows_raise():
    rec = _wizard()
    cantrips = next(f for f in rec["features"] if f["name"] == "Cantrips")
    cantrips["data_for_class_table"].append({"level": 1, "column_value": "9"})
    with pytest.raises(ParseError, match="conflicting"):
        parsers.parse_class(rec)


def test_non_numeric_table_value_raises():
    rec = _wizard()
    cantrips = next(f for f in rec["features"] if f["name"] == "Cantrips")
    cantrips["data_for_class_table"][0]["column_value"] = "—"
    with pytest.raises(ParseError, match="whole number"):
        parsers.parse_class(rec)


def test_bad_background_ability_raises():
    rec = copy.deepcopy(by_key(load("backgrounds"), "srd-2024_acolyte"))
    rec["benefits"][0]["desc"] = "Intelligence, Wisdom"
    with pytest.raises(ParseError, match="srd-2024_acolyte.*ability_score"):
        parsers.parse_background(rec)


def test_missing_background_benefit_raises():
    rec = copy.deepcopy(by_key(load("backgrounds"), "srd-2024_acolyte"))
    rec["benefits"] = [b for b in rec["benefits"] if b["type"] != "feat"]
    with pytest.raises(ParseError, match="benefits\\[feat\\]"):
        parsers.parse_background(rec)


def test_unknown_feat_type_raises():
    rec = copy.deepcopy(by_key(load("feats"), "srd-2024_alert"))
    rec["type"] = "Mystery"
    with pytest.raises(ParseError, match="srd-2024_alert.*type"):
        parsers.parse_feat(rec)


def test_species_without_speed_raises():
    rec = copy.deepcopy(by_key(load("species"), "srd-2024_elf"))
    rec["traits"] = [t for t in rec["traits"] if t["type"] != "SPEED"]
    with pytest.raises(ParseError, match="srd-2024_elf.*SPEED"):
        parsers.parse_species(rec)


def test_bad_spell_level_raises():
    rec = copy.deepcopy(by_key(load("spells"), "srd-2024_fireball"))
    rec["level"] = 12
    with pytest.raises(ParseError, match="srd-2024_fireball"):
        parsers.parse_spell(rec)


def test_not_a_record_raises():
    with pytest.raises(ParseError):
        parsers.parse_spell({"key": "srd-2024_x"})


def test_subclass_keeps_desc_and_base_class_has_none(parsed_classes):
    assert parsed_classes["srd-2024_thief"].desc
    assert parsed_classes["srd-2024_rogue"].desc is None


# ---------------------------------------------------------------- legacy (2014) subclasses


def _legacy(parent: str = "srd_cleric", doc: str = "toh", levels: tuple[int, ...] = (1, 6)) -> dict:
    return {
        "key": "toh_storm-domain", "name": "Storm Domain", "desc": "Thunder.", "hit_dice": None,
        "saving_throws": [], "subclass_of": {"key": parent, "name": "Cleric"},
        "document": {"key": doc, "name": "Tome of Heroes", "display_name": "Tome of Heroes"},
        "features": [
            {"key": f"f{lv}", "name": f"Feature {lv}", "desc": "x", "feature_type": "CLASS_LEVEL_FEATURE",
             "gained_at": [{"level": lv, "detail": None}]}
            for lv in levels
        ],
    }


def test_legacy_subclass_moves_to_2024_parent_and_level_3():
    sub = parsers.parse_legacy_subclass(_legacy())
    assert sub.subclass_of == "srd-2024_cleric"
    assert sub.source == "Tome of Heroes"
    assert [f.level for f in sub.features] == [3, 6]


@pytest.mark.parametrize(
    "record",
    [_legacy(doc="srd-2014"), _legacy(parent="a5e_cleric"), _legacy(parent="srd-2024_cleric"), _legacy(levels=())],
    ids=["srd-2014 reprinted", "other system", "already 2024", "no features"],
)
def test_legacy_subclass_skipped(record):
    assert parsers.parse_legacy_subclass(record) is None


def test_legacy_subclass_ignores_2024_fixtures():
    assert all(parsers.parse_legacy_subclass(c) is None for c in CLASSES)


# ---------------------------------------------------------------- items (full contract)


def test_every_srd_item_parses():
    items = load("items")
    assert len(items) == 203
    parsed = [parsers.parse_item(r) for r in items]
    assert len({i.key for i in parsed}) == 203


def test_parse_item_weapon_with_mastery_and_properties():
    sword = parsers.parse_item(by_key(load("items"), "srd-2024_greatsword"))
    assert (sword.category, sword.cost_gp, sword.weight_lb, sword.armor) == ("weapon", 50.0, 6.0, None)
    w = sword.weapon
    assert (w.damage_dice, w.damage_type, w.kind) == ("2d6", "Slashing", "martial")
    assert (w.range_normal, w.range_long) == (None, None)
    by_name = {p.name: p for p in w.properties}
    assert set(by_name) == {"Graze", "Heavy", "Two-Handed"}
    assert by_name["Graze"].type == "Mastery" and by_name["Graze"].desc
    assert by_name["Heavy"].type is None


def test_parse_item_ranged_weapon_range():
    bow = parsers.parse_item(by_key(load("items"), "srd-2024_shortbow")).weapon
    assert (bow.kind, bow.range_normal, bow.range_long) == ("simple", 80, 320)


def test_parse_item_armor_and_shield():
    items = load("items")
    chain = parsers.parse_item(by_key(items, "srd-2024_chain-mail"))
    assert chain.weapon is None and chain.cost_gp == 75.0 and chain.weight_lb == 55.0
    assert chain.armor.model_dump() == {"ac_base": 16, "ac_add_dexmod": False, "ac_cap_dexmod": None, "is_shield": False}
    shield = parsers.parse_item(by_key(items, "srd-2024_shield"))
    assert shield.armor.is_shield and shield.armor.ac_base == 2
    assert shield.as_armor() == parsers.parse_armor(by_key(items, "srd-2024_shield"))


def test_parse_item_pack_and_plain_gear():
    items = load("items")
    pack = parsers.parse_item(by_key(items, "srd-2024_dungeoneers-pack"))
    assert (pack.category, pack.cost_gp, pack.weight_lb, pack.weapon, pack.armor) == ("equipment-pack", 12.0, 55.0, None, None)
    assert "Backpack" in pack.desc
    rope = parsers.parse_item(by_key(items, "srd-2024_rope"))
    assert rope.weapon is None and rope.armor is None and rope.as_armor() is None


def test_parse_item_rejects_weapon_without_kind():
    rec = dict(by_key(load("items"), "srd-2024_greatsword"))
    rec["weapon"] = {**rec["weapon"], "is_simple": False, "is_martial": False}
    with pytest.raises(parsers.ParseError):
        parsers.parse_item(rec)
