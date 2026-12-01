from app.services.rules.contracts import (
    CharacterChoices, ClassOptions, CountRow, EquipmentOption, Level1Choices, OriginFeatChoices, RefBackground,
    RefClass, RefFeat, RefSpecies, RefSpell, SkillChoice, SpeciesChoices, SpellSlotRow,
)
from app.services.rules.derive import Ref

K = "srd-2024_"
SKILLS = ["Athletics", "Arcana", "Stealth", "Perception"]
# name: (cantrips, prepared, slots)
CLASSES = {
    "barbarian": (0, 0, []), "bard": (2, 4, [2]), "cleric": (3, 4, [2]), "druid": (2, 4, [2]),
    "fighter": (0, 0, []), "monk": (0, 0, []), "paladin": (0, 2, [2]), "ranger": (0, 2, [2]),
    "rogue": (0, 0, []), "sorcerer": (4, 2, [2]), "warlock": (2, 2, [1]), "wizard": (3, 4, [2]),
}
CASTER_CLASSES = [k for k, v in CLASSES.items() if v[2]]


def _rows(n):
    return [CountRow(level=1, count=n)] if n else []


def make_ref() -> Ref:
    r = Ref()
    for name, (cant, prep, slots) in CLASSES.items():
        r.classes[K + name] = RefClass(
            key=K + name, name=name.title(), hit_die=8, spellcasting_ability="int" if slots else None,
            skill_choice=SkillChoice(count=2, options=SKILLS), cantrips=_rows(cant), prepared_spells=_rows(prep),
            spell_slots=[SpellSlotRow(level=1, slots=slots)] if slots else [],
            equipment_options=[EquipmentOption(letter="A", text="Kit A"), EquipmentOption(letter="B", text="Gold")],
        )
    r.species[K + "dwarf"] = RefSpecies(key=K + "dwarf", name="Dwarf")
    r.species[K + "human"] = RefSpecies(key=K + "human", name="Human")
    r.species[K + "elf"] = RefSpecies(key=K + "elf", name="Elf")
    eq = [EquipmentOption(letter="A", text="Spear, 14 GP")]
    for key, abil, feat in [("soldier", ["str", "dex", "con"], "savage-attacker"),
                            ("acolyte", ["int", "wis", "cha"], "magic-initiate"),
                            ("crafter", ["str", "dex", "int"], "skilled")]:
        r.backgrounds[K + key] = RefBackground(
            key=K + key, name=key.title(), abilities=abil, origin_feat=K + feat, skills=["Insight"],
            tool="Gaming Set", equipment_options=eq)
    for key, name, typ in [("savage-attacker", "Savage Attacker", "origin"), ("magic-initiate", "Magic Initiate", "origin"),
                           ("skilled", "Skilled", "origin"), ("alert", "Alert", "origin"),
                           ("defense", "Defense", "fighting_style"), ("grappler", "Grappler", "general")]:
        r.feats[K + key] = RefFeat(key=K + key, name=name, type=typ)
    lists = [K + c for c in CLASSES]
    for i in range(1, 5):
        r.spells[f"{K}cantrip{i}"] = RefSpell(key=f"{K}cantrip{i}", name=f"Cantrip {i}", level=0, class_keys=lists)
    for i in range(1, 9):
        r.spells[f"{K}spell{i}"] = RefSpell(key=f"{K}spell{i}", name=f"Spell {i}", level=1, class_keys=lists)
    r.spells[K + "big"] = RefSpell(key=K + "big", name="Big", level=3, class_keys=lists)
    r.spells[K + "offlist"] = RefSpell(key=K + "offlist", name="Offlist", level=1, class_keys=[K + "nobody"])
    r.spells[K + "offcantrip"] = RefSpell(key=K + "offcantrip", name="Offcantrip", level=0, class_keys=[K + "nobody"])
    return r


def build(cls="fighter", bg="soldier", species="dwarf", **override) -> CharacterChoices:
    """A complete valid level-1 character."""
    cant, prep, slots = CLASSES[cls]
    l1 = Level1Choices(
        skills=["Athletics", "Arcana"],
        origin_feat_choices=OriginFeatChoices(),
        class_options=ClassOptions(),
        cantrips=[f"{K}cantrip{i}" for i in range(1, cant + 1)],
        prepared_spells=[f"{K}spell{i}" for i in range(1, prep + 1)],
        class_equipment="A", background_equipment="A",
    )
    if cls == "fighter":
        l1.fighting_style = K + "defense"
    if cls == "cleric":
        l1.class_options.divine_order = "protector"
    if cls == "druid":
        l1.class_options.primal_order = "warden"
    if cls == "rogue":
        l1.class_options.expertise = ["Athletics", "Arcana"]
    if cls == "warlock":
        l1.class_options.invocations = ["Pact of the Tome"]
    if cls == "wizard":
        l1.spellbook = [f"{K}spell{i}" for i in range(1, 7)]
    if bg == "acolyte":
        l1.origin_feat_choices = OriginFeatChoices(
            spell_list=K + "wizard", cantrips=[K + "cantrip1", K + "cantrip2"], spell=K + "spell1",
            spellcasting_ability="int")
    if bg == "crafter":
        l1.origin_feat_choices = OriginFeatChoices(skills_or_tools=["Stealth", "Perception", "Thieves' Tools"])
    sc = SpeciesChoices()
    if species == "human":
        sc = SpeciesChoices(size="Small", skill="Stealth", origin_feat=K + "alert")
    if species == "elf":
        sc = SpeciesChoices(lineage="high_elf", spellcasting_ability="wis")
    bonus = {"str": 2, "dex": 1} if bg != "acolyte" else {"int": 2, "wis": 1}
    if bg == "crafter":
        bonus = {"str": 2, "int": 1}
    data = dict(
        name="T", class_key=K + cls, background_key=K + bg, species_key=K + species, species_choices=sc,
        ability_method="standard_array",
        base_scores={"str": 15, "dex": 14, "con": 13, "int": 12, "wis": 10, "cha": 8},
        background_bonus=bonus, level_1_choices=l1,
    )
    data.update(override)
    return CharacterChoices(**data)
