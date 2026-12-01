from app.services.rules.contracts import (
    CharacterChoices, ClassOptions, CountRow, EquipmentOption, FeatureText, Level1Choices, LevelChoices,
    OriginFeatChoices, RefArmor, RefBackground, RefClass, RefFeat, RefSpecies, RefSpell, SkillChoice, SpeciesChoices,
    SpellSlotRow,
)
from app.services.rules.derive import Ref
from app.services.rules.pending import pending_choices
from app.services.rules.tables import class_options as T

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


FEAT_LEVELS = {"fighter": [4, 6, 8, 12, 14, 16, 19], "rogue": [4, 8, 10, 12, 16, 19]}
DEFAULT_FEAT_LEVELS = [4, 8, 12, 16, 19]  # 19 is listed on purpose: Epic Boon replaces the ASI there


def _level_rows(name, cant, prep, slots):
    """Per-level rows: cantrips +1 at 4 and 10, prepared +1 per level, one slot per spell level up to 9."""
    if not slots:
        return [], [], []
    cantrips = [CountRow(level=l, count=cant + (l >= 4) + (l >= 10)) for l in range(1, 21)] if cant else []
    prepared = [CountRow(level=l, count=prep + l - 1) for l in range(1, 21)] if prep else []
    slot_rows = [SpellSlotRow(level=1, slots=slots)] + [
        SpellSlotRow(level=l, slots=[2] * min(9, (l + 1) // 2)) for l in range(2, 21)]
    return cantrips, prepared, slot_rows


def make_ref() -> Ref:
    r = Ref()
    for name, (cant, prep, slots) in CLASSES.items():
        cantrips, prepared, slot_rows = _level_rows(name, cant, prep, slots)
        r.classes[K + name] = RefClass(
            key=K + name, name=name.title(), hit_die=8, spellcasting_ability="int" if slots else None,
            skill_choice=SkillChoice(count=2, options=SKILLS), cantrips=cantrips or _rows(cant),
            prepared_spells=prepared or _rows(prep), spell_slots=slot_rows,
            feat_levels=FEAT_LEVELS.get(name, DEFAULT_FEAT_LEVELS),
            features=[FeatureText(name="Core", level=1), FeatureText(name="Mid", level=5),
                      FeatureText(name="Capstone", level=20)],
            equipment_options=[EquipmentOption(letter="A", text="Kit A"), EquipmentOption(letter="B", text="Gold")],
        )
        r.classes[f"{K}{name}-sub"] = RefClass(
            key=f"{K}{name}-sub", name=f"{name.title()} Sub", subclass_of=K + name,
            features=[FeatureText(name=f"{name} sub 3", level=3), FeatureText(name=f"{name} sub 11", level=11)],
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
                           ("defense", "Defense", "fighting_style"), ("dueling", "Dueling", "fighting_style"),
                           ("grappler", "Grappler", "general"), ("tough", "Tough", "general"),
                           ("lucky", "Lucky", "origin"), ("fate", "Boon of Fate", "epic_boon")]:
        r.feats[K + key] = RefFeat(key=K + key, name=name, type=typ)
    lists = [K + c for c in CLASSES]
    for i in range(1, 5):
        r.spells[f"{K}cantrip{i}"] = RefSpell(key=f"{K}cantrip{i}", name=f"Cantrip {i}", level=0, class_keys=lists)
    for i in range(1, 9):
        r.spells[f"{K}spell{i}"] = RefSpell(key=f"{K}spell{i}", name=f"Spell {i}", level=1, class_keys=lists)
    for lvl in range(0, 10):
        for i in range(1, 41):
            r.spells[f"{K}pool{lvl}_{i}"] = RefSpell(key=f"{K}pool{lvl}_{i}", name=f"Pool {lvl}-{i}", level=lvl, class_keys=lists)
    for k, n, b, d, cap in [("leather-armor", "Leather Armor", 11, True, None), ("chain-mail", "Chain Mail", 16, False, None),
                           ("studded-leather-armor", "Studded Leather Armor", 12, True, None),
                           ("chain-shirt", "Chain Shirt", 13, True, 2)]:
        r.armor[K + k] = RefArmor(key=K + k, name=n, ac_base=b, ac_add_dexmod=d, ac_cap_dexmod=cap)
    r.armor[K + "shield"] = RefArmor(key=K + "shield", name="Shield", ac_base=2, is_shield=True)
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


ASI_CYCLE = ["str", "dex", "con", "int", "wis", "cha"]


def level_up(c: CharacterChoices, ref: Ref) -> CharacterChoices:
    """Add one valid level, driven by ``pending_choices`` (so pending must say exactly what validate needs)."""
    p = pending_choices(c, ref)
    assert p.next_level == c_level(c) + 1, p
    cls = ref.classes[c.class_key]
    taken_spells = set(c.level_1_choices.cantrips) | set(c.level_1_choices.prepared_spells)
    book = list(c.level_1_choices.spellbook)
    known = {"expertise": set(c.level_1_choices.class_options.expertise)}
    opts = ClassOptions()
    for lv in c.levels:
        taken_spells |= set(lv.new_cantrips) | set(lv.new_spells)
        book += [k for k in lv.class_options.other.get("spellbook", "").split(",") if k]
        known["expertise"] |= set(lv.class_options.expertise)
    used = lambda f: set(getattr(c.level_1_choices.class_options, f)).union(  # noqa: E731
        *[set(getattr(lv.class_options, f)) for lv in c.levels])

    def pick(level, n, pool_keys, exclude):
        keys = [k for k in pool_keys if k not in exclude and r_level(ref, k) is not None and level(r_level(ref, k))]
        assert len(keys) >= n
        return keys[:n]

    def spells(n, lo, hi, exclude, within=None):
        pool = within if within is not None else sorted(ref.spells)
        return pick(lambda lvl: lo <= lvl <= hi, n, [k for k in pool if cls.key in ref.spells[k].class_keys], exclude)

    lv = LevelChoices(level=p.next_level)
    sub_key = c.subclass_key
    if p.needs_subclass:
        lv.subclass = f"{cls.key}-sub"
        sub_key = lv.subclass
    if p.asi_or_feat:
        n = sum(1 for x in c.levels if x.asi) * 2
        lv.asi = {ASI_CYCLE[n % 6]: 1, ASI_CYCLE[(n + 1) % 6]: 1}
    if p.boon:
        lv.boon, lv.asi = K + "fate", {"con": 1}
    lv.new_cantrips = spells(p.new_cantrips, 0, 0, taken_spells)
    other = {}
    if "spellbook" in p.class_options:
        added = spells(2, 1, p.max_spell_level, set(book) | taken_spells)
        other["spellbook"] = ",".join(added)
        lv.new_spells = spells(p.new_spells, 1, p.max_spell_level, taken_spells, within=book + added)
    else:
        lv.new_spells = spells(p.new_spells, 1, p.max_spell_level, taken_spells)
    if "fighting_style" in p.class_options:
        other["fighting_style"] = K + "dueling"
    if "expertise" in p.class_options:
        n = 2 if cls.name in ("Rogue", "Bard") else 1
        opts.expertise = [x for x in ["Athletics", "Arcana", "Insight", "Thieves' Tools"] if x not in known["expertise"]][:n]
    if "invocations" in p.class_options:
        opts.invocations = [x for x in T.INVOCATION_NAMES if x not in used("invocations")][: _grow(cls.name, T.INVOCATIONS_BY_LEVEL, p.next_level)]
    if "metamagic" in p.class_options:
        opts.metamagic = [x for x in T.METAMAGIC_NAMES if x not in used("metamagic")][: _grow(cls.name, T.METAMAGIC_BY_LEVEL, p.next_level)]
    opts.other = other
    lv.class_options = opts
    return c.model_copy(update={"levels": [*c.levels, lv], "subclass_key": sub_key})


def _grow(name, table, level):
    t = table.get(name, {})
    return T.total_at(t, level) - T.total_at(t, level - 1)


def c_level(c) -> int:
    return 1 + len(c.levels)


def r_level(ref, key):
    return ref.spells[key].level


def build_level(cls: str, level: int, ref: Ref, **override) -> CharacterChoices:
    c = build(cls, **override)
    for _ in range(level - 1):
        c = level_up(c, ref)
    return c
