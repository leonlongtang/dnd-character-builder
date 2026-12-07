import pytest

from app.services.rules.contracts import (
    CharacterChoices, EquipmentOption, Level1Choices, OriginFeatChoices, RefArmor, RefBackground,
    RefClass, RefFeat, RefSpecies, RefSpell, SkillChoice, SpeciesChoices, SpellSlotRow,
)
from app.services.rules.derive import MissingRef, Ref, derive_sheet

K = "srd-2024_"
# name: (hit die, saves, caster ability, level-1 slots)
CLASSES = {
    "barbarian": (12, ["str", "con"], None, []),
    "bard": (8, ["dex", "cha"], "cha", [2]),
    "cleric": (8, ["wis", "cha"], "wis", [2]),
    "druid": (8, ["int", "wis"], "wis", [2]),
    "fighter": (10, ["str", "con"], None, []),
    "monk": (8, ["str", "dex"], None, []),
    "paladin": (10, ["wis", "cha"], "cha", [2]),
    "ranger": (10, ["str", "dex"], "wis", [2]),
    "rogue": (8, ["dex", "int"], None, []),
    "sorcerer": (6, ["con", "cha"], "cha", [2]),
    "warlock": (8, ["wis", "cha"], "cha", [1]),
    "wizard": (6, ["int", "wis"], "int", [2]),
}


def make_ref() -> Ref:
    ref = Ref()
    for name, (die, saves, ab, slots) in CLASSES.items():
        ref.classes[K + name] = RefClass(
            key=K + name, name=name.title(), hit_die=die, saves=saves, spellcasting_ability=ab,
            spell_slots=[SpellSlotRow(level=1, slots=slots)] if slots else [],
            skill_choice=SkillChoice(count=2, options=["Athletics", "Arcana"]),
            equipment_options=[EquipmentOption(letter="A", text="Kit A"), EquipmentOption(letter="B", text="Gold")],
        )
    ref.species[K + "human"] = RefSpecies(key=K + "human", name="Human")
    ref.species[K + "dwarf"] = RefSpecies(key=K + "dwarf", name="Dwarf")
    ref.backgrounds[K + "soldier"] = RefBackground(
        key=K + "soldier", name="Soldier", abilities=["str", "dex", "con"], origin_feat=K + "savage-attacker",
        skills=["Athletics", "Intimidation"], tool="Gaming Set",
        equipment_options=[EquipmentOption(letter="A", text="Spear, 14 GP")],
    )
    for key, name, typ in [("savage-attacker", "Savage Attacker", "origin"), ("skilled", "Skilled", "origin"),
                           ("defense", "Defense", "fighting_style")]:
        ref.feats[K + key] = RefFeat(key=K + key, name=name, type=typ, text=f"{name} text")
    ref.spells[K + "light"] = RefSpell(key=K + "light", name="Light", level=0)
    ref.spells[K + "shield"] = RefSpell(key=K + "shield", name="Shield", level=1)
    ref.armor[K + "chain-mail"] = RefArmor(key=K + "chain-mail", name="Chain Mail", ac_base=16)
    for k, n, b, d, cap in [("leather-armor", "Leather Armor", 11, True, None),
                            ("studded-leather-armor", "Studded Leather Armor", 12, True, None),
                            ("chain-shirt", "Chain Shirt", 13, True, 2)]:
        ref.armor[K + k] = RefArmor(key=K + k, name=n, ac_base=b, ac_add_dexmod=d, ac_cap_dexmod=cap)
    ref.armor[K + "shield"] = RefArmor(key=K + "shield", name="Shield", ac_base=2, is_shield=True)
    return ref


def char(cls="fighter", scores=None, bonus=None, species="dwarf", **kw) -> CharacterChoices:
    base = {"str": 15, "dex": 14, "con": 13, "int": 12, "wis": 10, "cha": 8}
    base.update(scores or {})
    return CharacterChoices(
        name="T", class_key=K + cls, background_key=K + "soldier",
        species_key=K + species, ability_method="standard_array", base_scores=base, background_bonus=bonus or {"str": 2, "con": 1}, **kw,
    )


@pytest.mark.parametrize("cls", CLASSES)
def test_every_class_builds_complete_sheet(cls):
    die, saves, ab, slots = CLASSES[cls]
    c = char(cls, level_1_choices=Level1Choices(skills=["Arcana", "Athletics"], class_equipment="A",
                                                background_equipment="A"))
    s = derive_sheet(c, make_ref())
    assert s.scores["str"] == 17 and s.scores["con"] == 14 and s.scores["dex"] == 14
    assert s.proficiency_bonus == 2 and s.initiative == 2
    assert s.max_hp == die + 2 + 1  # Dwarven Toughness
    assert s.current_hp == s.max_hp
    assert [x.ability for x in s.saves if x.proficient] == saves
    assert len(s.skills) == 18 and s.tools == ["Gaming Set"]
    assert {x.name for x in s.skills if x.proficient} == {"Arcana", "Athletics", "Intimidation"}
    assert s.spell_slots == slots
    assert s.equipment == ["Kit A", "Spear, 14 GP"]
    assert s.feats == ["Savage Attacker"]
    if ab:
        assert s.spellcasting.ability == ab
        assert s.spellcasting.save_dc == 8 + 2 + s.modifiers[ab]
        assert s.spellcasting.attack_bonus == 2 + s.modifiers[ab]
    else:
        assert s.spellcasting is None


def test_fighter_chain_mail_defense():
    c = char("fighter", level_1_choices=Level1Choices(fighting_style=K + "defense", class_equipment="A"))
    s = derive_sheet(c, make_ref())
    assert s.ac == 17 and "Defense" in s.feats


def test_chain_mail_and_shield_paladin():
    c = char("paladin", level_1_choices=Level1Choices(class_equipment="A"))
    assert derive_sheet(c, make_ref()).ac == 18


def test_barbarian_unarmored():
    c = char("barbarian", level_1_choices=Level1Choices(class_equipment="B"))
    assert derive_sheet(c, make_ref()).ac == 10 + 2 + 2  # dex 14, con 14


def test_monk_unarmored():
    c = char("monk", scores={"wis": 16})
    assert derive_sheet(c, make_ref()).ac == 10 + 2 + 3


def test_unarmored_default_and_defense_needs_armor():
    c = char("wizard", level_1_choices=Level1Choices(fighting_style=K + "defense"))
    assert derive_sheet(c, make_ref()).ac == 12


def test_wizard_spells_and_hp():
    c = char("wizard", scores={"int": 16}, bonus={"int": 2, "con": 1},
             level_1_choices=Level1Choices(cantrips=[K + "light"], prepared_spells=[K + "shield"],
                                           spellbook=[K + "shield"]))
    s = derive_sheet(c, make_ref())
    assert s.cantrips == ["Light"] and s.prepared == ["Shield"] and s.spellbook == ["Shield"]
    assert s.spellcasting.save_dc == 8 + 2 + 4
    assert s.max_hp == 6 + 2 + 1


def test_human_skilled():
    c = char("fighter", species="human",
             species_choices=SpeciesChoices(skill="Perception", origin_feat=K + "skilled", size="Medium"),
             level_1_choices=Level1Choices(origin_feat_choices=OriginFeatChoices(
                 skills_or_tools=["Stealth", "Gaming Set", "Thieves' Tools"])))
    s = derive_sheet(c, make_ref())
    assert {"Savage Attacker", "Skilled"} == set(s.feats)
    prof = {x.name for x in s.skills if x.proficient}
    assert {"Perception", "Stealth"} <= prof
    assert s.tools == ["Gaming Set", "Thieves' Tools"]
    assert s.passive_perception == 10 + 0 + 2


def test_hp_lost_and_cap():
    c = char("fighter", scores={"str": 19}, hp_lost=100)
    s = derive_sheet(c, make_ref())
    assert s.scores["str"] == 20 and s.current_hp == 0


@pytest.mark.parametrize("mutate,path", [
    (lambda c: c.model_copy(update={"class_key": K + "nope"}), "class_key"),
    (lambda c: c.model_copy(update={"species_key": K + "nope"}), "species_key"),
    (lambda c: c.model_copy(update={"level_1_choices": Level1Choices(cantrips=[K + "nope"])}),
     "level_1_choices.cantrips"),
    (lambda c: c.model_copy(update={"level_1_choices": Level1Choices(fighting_style=K + "nope")}),
     "level_1_choices.fighting_style"),
    (lambda c: c.model_copy(update={"level_1_choices": Level1Choices(class_equipment="Z")}),
     "level_1_choices.class_equipment"),
])
def test_missing_ref(mutate, path):
    with pytest.raises(MissingRef) as e:
        derive_sheet(mutate(char()), make_ref())
    assert e.value.error.code == "missing_ref" and e.value.error.path == path


def test_missing_armor_ref():
    ref = make_ref()
    del ref.armor[K + "chain-mail"]
    with pytest.raises(MissingRef):
        derive_sheet(char(level_1_choices=Level1Choices(class_equipment="A")), ref)


def _feat(ref, key, name):
    ref.feats[K + key] = RefFeat(key=K + key, name=name, type="origin", text=f"{name} text")


def test_dwarven_toughness_adds_hp_per_level():
    s = derive_sheet(char("fighter", species="dwarf"), make_ref())
    assert s.max_hp == 10 + 2 + 1
    s = derive_sheet(char("fighter", species="human"), make_ref())
    assert s.max_hp == 10 + 2


def test_tough_feat_adds_two_hp_per_level():
    ref = make_ref()
    _feat(ref, "tough", "Tough")
    ref.backgrounds[K + "soldier"].origin_feat = K + "tough"
    s = derive_sheet(char("fighter", species="human"), ref)
    assert s.max_hp == 10 + 2 + 2
    s = derive_sheet(char("fighter", species="dwarf"), ref)
    assert s.max_hp == 10 + 2 + 2 + 1


def test_alert_adds_proficiency_to_initiative():
    ref = make_ref()
    _feat(ref, "alert", "Alert")
    ref.backgrounds[K + "soldier"].origin_feat = K + "alert"
    s = derive_sheet(char("fighter"), ref)
    assert s.initiative == 2 + 2
    assert derive_sheet(char("fighter"), make_ref()).initiative == 2


def test_missing_hit_die_raises_missing_ref():
    ref = make_ref()
    ref.classes[K + "fighter"].hit_die = None
    with pytest.raises(MissingRef) as e:
        derive_sheet(char("fighter"), ref)
    assert e.value.error.code == "missing_ref" and e.value.error.path == "class_key"


def test_missing_armor_names_class_source(monkeypatch):
    ref = make_ref()
    del ref.armor[K + "chain-mail"]
    with pytest.raises(MissingRef) as e:
        derive_sheet(char("fighter", level_1_choices=Level1Choices(class_equipment="A")), ref)
    assert e.value.error.path == "level_1_choices.class_equipment"


def test_missing_armor_names_background_source(monkeypatch):
    from app.services.rules.tables import equipment
    monkeypatch.setitem(equipment.BACKGROUND_EQUIPMENT_ARMOR, K + "soldier", {"A": (K + "nonexistent",)})
    c = char("wizard", level_1_choices=Level1Choices(background_equipment="A"))
    with pytest.raises(MissingRef) as e:
        derive_sheet(c, make_ref())
    assert e.value.error.path == "level_1_choices.background_equipment"


def test_missing_background_ref():
    c = char("fighter")
    c.background_key = K + "nope"
    with pytest.raises(MissingRef) as e:
        derive_sheet(c, make_ref())
    assert e.value.error.path == "background_key"


def test_missing_feat_ref():
    ref = make_ref()
    ref.backgrounds[K + "soldier"].origin_feat = K + "ghost"
    with pytest.raises(MissingRef) as e:
        derive_sheet(char("fighter"), ref)
    assert e.value.error.path == "background_key"


def test_missing_spellbook_ref():
    c = char("wizard", level_1_choices=Level1Choices(spellbook=[K + "ghost"]))
    with pytest.raises(MissingRef) as e:
        derive_sheet(c, make_ref())
    assert e.value.error.path == "level_1_choices.spellbook"


# ---------------------------------------------------------------- speed


def _levels(n):
    from app.services.rules.contracts import LevelChoices
    return [LevelChoices(level=lv) for lv in range(2, n + 1)]


def test_speed_from_species():
    ref = make_ref()
    ref.species[K + "goliath"] = RefSpecies(key=K + "goliath", name="Goliath", speed=35)
    assert derive_sheet(char("fighter", species="goliath"), ref).speed == 35
    assert derive_sheet(char("fighter"), ref).speed == 30  # no speed in data -> 30


def test_wood_elf_adds_5():
    ref = make_ref()
    ref.species[K + "elf"] = RefSpecies(key=K + "elf", name="Elf", speed=30)
    wood = char("fighter", species="elf", species_choices=SpeciesChoices(lineage="wood_elf"))
    high = char("fighter", species="elf", species_choices=SpeciesChoices(lineage="high_elf"))
    assert derive_sheet(wood, ref).speed == 35 and derive_sheet(high, ref).speed == 30


@pytest.mark.parametrize("level,speed", [(1, 30), (2, 40), (5, 40), (6, 45), (18, 60)])
def test_monk_unarmored_movement(level, speed):
    assert derive_sheet(char("monk", levels=_levels(level)), make_ref()).speed == speed


@pytest.mark.parametrize("equipment,level,speed", [("B", 4, 30), ("B", 5, 40), ("A", 5, 30)])
def test_barbarian_fast_movement_not_in_heavy_armor(equipment, level, speed, monkeypatch):
    from app.services.rules import derive
    heavy = [K + "chain-mail"] if equipment == "A" else []
    monkeypatch.setattr(derive, "armor_keys", lambda cls, ce, bg, be: heavy if ce else [])
    c = char("barbarian", levels=_levels(level), level_1_choices=Level1Choices(class_equipment=equipment))
    assert derive_sheet(c, make_ref()).speed == speed
