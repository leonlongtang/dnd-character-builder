"""Levels 2-20: derive, validate and pending_choices."""

import pytest
from builders import CLASSES, K, build, build_level, level_up

from app.services.rules.contracts import CharacterChoices, LevelChoices
from app.services.rules.derive import derive_sheet
from app.services.rules.pending import pending_choices
from app.services.rules.validate import validate


def codes(errors):
    return {(e.path, e.code) for e in errors}


def with_level(c: CharacterChoices, i: int, **kw) -> CharacterChoices:
    levels = [lv.model_dump() for lv in c.levels]
    levels[i].update(kw)
    return CharacterChoices.model_validate({**c.model_dump(), "levels": levels})


@pytest.mark.parametrize("cls", list(CLASSES))
def test_full_build_per_class_derives_and_validates_at_every_level(cls, ref):
    c = build(cls)
    for n in range(1, 21):
        assert validate(c, ref) == [], (cls, n)
        sheet = derive_sheet(c, ref)
        assert sheet.level == n
        assert sheet.proficiency_bonus == 2 + (n - 1) // 4
        assert "Core" in [f.name for f in sheet.features] and ("Mid" in [f.name for f in sheet.features]) == (n >= 5)
        assert (f"{cls} sub 3" in [f.name for f in sheet.features]) == (n >= 3)
        assert (f"{cls} sub 11" in [f.name for f in sheet.features]) == (n >= 11)
        if n < 20:
            c = level_up(c, ref)
    assert [f.name for f in derive_sheet(c, ref).features].count("Capstone") == 1
    assert pending_choices(c, ref).next_level is None


def test_level_5_fighter(ref):
    c = build_level("fighter", 5, ref)
    assert validate(c, ref) == []
    assert c.levels[1].subclass == K + "fighter-sub" and c.subclass_key == K + "fighter-sub"
    assert c.levels[2].asi  # level 4 ASI
    assert c.levels[0].asi is None and c.levels[1].asi is None and c.levels[3].asi is None
    s = derive_sheet(c, ref)
    assert s.level == 5 and s.proficiency_bonus == 3
    assert sum(s.scores.values()) == sum(derive_sheet(build("fighter"), ref).scores.values()) + 2
    assert s.max_hp == 8 + 1 + 4 * (8 // 2 + 1 + 1) + 5  # d8 level 1 (+con 1), 4 levels, Dwarf +1 per level


def test_level_20_wizard(ref):
    c = build_level("wizard", 20, ref)
    assert validate(c, ref) == []
    s = derive_sheet(c, ref)
    assert s.level == 20 and s.proficiency_bonus == 6
    assert len(s.spellbook) == 6 + 2 * 19
    assert len(s.prepared) == 4 + 19 and len(s.cantrips) == 5
    assert set(s.prepared) <= set(s.spellbook)
    assert len(s.spell_slots) == 9
    assert max(v for v in s.scores.values()) <= 20


def test_level_19_boon_raises_cap_to_30(ref):
    c = build_level("fighter", 19, ref)
    assert validate(c, ref) == []
    boon = c.levels[-1]
    assert boon.boon == K + "fate" and boon.asi == {"con": 1}
    s = derive_sheet(c, ref)
    assert K + "fate" not in s.feats and "Boon of Fate" in s.feats
    # push CON to 20 through ASIs, then the boon takes it to 21
    c20 = c.model_copy(update={"base_scores": {**c.base_scores, "con": 20}})
    c20 = c20.model_copy(update={"levels": [lv.model_copy(update={"asi": None}) if lv.asi and not lv.boon else lv
                                           for lv in c20.levels]})
    assert derive_sheet(c20, ref).scores["con"] == 21  # the boon is the only way past 20


def test_asi_cannot_exceed_20_but_boon_can_exceed_20(ref):
    c = build_level("fighter", 4, ref)
    i = next(i for i, lv in enumerate(c.levels) if lv.asi)
    capped = c.model_copy(update={"base_scores": {**c.base_scores, "con": 19}})
    bad = with_level(capped, i, asi={"con": 2})
    assert (f"levels[{i}].asi.con", "score_cap") in codes(validate(bad, ref))


def test_boon_required_at_19_and_not_before(ref):
    c = build_level("rogue", 19, ref)
    assert (f"levels[17].boon", "required") in codes(validate(with_level(c, 17, boon=None), ref))
    early = with_level(c, 4, boon=K + "fate")
    assert ("levels[4].boon", "not_applicable") in codes(validate(early, ref))
    notboon = with_level(c, 17, boon=K + "grappler")
    assert ("levels[17].boon", "invalid_option") in codes(validate(notboon, ref))


def test_wrong_subclass_level_rejected(ref):
    c = build_level("fighter", 4, ref)
    assert ("levels[1].subclass", "required") in codes(validate(with_level(c, 1, subclass=None), ref))
    at2 = with_level(c, 0, subclass=K + "fighter-sub")
    assert ("levels[0].subclass", "subclass_level") in codes(validate(at2, ref))
    at4 = with_level(c, 2, subclass=K + "fighter-sub")
    assert ("levels[2].subclass", "subclass_level") in codes(validate(at4, ref))
    early = c.model_copy(update={"levels": [], "subclass_key": K + "fighter-sub"})
    assert ("subclass_key", "subclass_level") in codes(validate(early, ref))


def test_subclass_must_belong_to_class(ref):
    c = build_level("fighter", 3, ref)
    bad = with_level(c, 1, subclass=K + "wizard-sub")
    assert ("levels[1].subclass", "subclass_wrong_class") in codes(validate(bad, ref))
    missing = with_level(c, 1, subclass=K + "nope")
    assert ("levels[1].subclass", "missing_ref") in codes(validate(missing, ref))
    mismatch = c.model_copy(update={"subclass_key": K + "wizard-sub"})
    assert ("subclass_key", "subclass_mismatch") in codes(validate(mismatch, ref))


def test_asi_or_feat_only_at_class_feat_levels_from_data(ref):
    # fixture data: Fighter has ASIs at 4, 6, 8, ...; Wizard at 4, 8, ...
    fighter6 = build_level("fighter", 6, ref)
    assert fighter6.levels[4].asi
    wiz6 = build_level("wizard", 6, ref)
    assert wiz6.levels[4].asi is None
    extra = with_level(wiz6, 4, asi={"str": 2})
    assert ("levels[4].asi", "not_applicable") in codes(validate(extra, ref))
    missing = with_level(fighter6, 4, asi=None)
    assert ("levels[4].asi", "required") in codes(validate(missing, ref))
    rogue10 = build_level("rogue", 10, ref)
    assert rogue10.levels[8].asi  # Rogue's extra ASI at 10


def test_asi_shapes(ref):
    c = build_level("wizard", 4, ref)
    for asi in ({"str": 2}, {"str": 1, "dex": 1}):
        assert validate(with_level(c, 2, asi=asi), ref) == []
    for asi in ({"str": 3}, {"str": 1}, {"str": 1, "dex": 1, "con": 1}, {"str": 2, "dex": 2}):
        assert ("levels[2].asi", "asi_shape") in codes(validate(with_level(c, 2, asi=asi), ref))


def test_general_feat_and_grappler(ref):
    c = build_level("wizard", 4, ref)
    tough = with_level(c, 2, asi=None, feat=K + "tough")
    assert validate(tough, ref) == []
    assert "Tough" in derive_sheet(tough, ref).feats
    assert derive_sheet(tough, ref).max_hp == derive_sheet(with_level(c, 2, asi={"str": 2}), ref).max_hp + 2 * 4
    both = with_level(c, 2, feat=K + "tough")
    assert ("levels[2].asi", "asi_with_feat") in codes(validate(both, ref))
    origin = with_level(c, 2, asi=None, feat=K + "lucky")
    assert ("levels[2].feat", "invalid_option") in codes(validate(origin, ref))
    grap = with_level(c, 2, asi={"dex": 1}, feat=K + "grappler")
    assert validate(grap, ref) == []
    assert derive_sheet(grap, ref).scores["dex"] == derive_sheet(build_level("wizard", 3, ref), ref).scores["dex"] + 1
    for bad in (None, {"con": 1}, {"str": 2}):
        got = codes(validate(with_level(c, 2, asi=bad, feat=K + "grappler"), ref))
        assert ("levels[2].asi", "grappler_asi") in got


def test_con_asi_raises_max_hp_for_all_levels(ref):
    c = build_level("fighter", 8, ref, species="elf")
    i = next(i for i, lv in enumerate(c.levels) if lv.asi)
    no_con = with_level(c, i, asi={"str": 2})
    # base con 13 (+1); +2 makes 15 (+2): every one of the 8 levels gains 1 HP.
    with_con = with_level(c, i, asi={"con": 2})
    assert derive_sheet(with_con, ref).max_hp - derive_sheet(no_con, ref).max_hp == 8
    # and a character at level 4 has the same retroactive effect on its earlier levels
    c4 = build_level("fighter", 4, ref, species="elf")
    j = next(i for i, lv in enumerate(c4.levels) if lv.asi)
    assert derive_sheet(with_level(c4, j, asi={"con": 2}), ref).max_hp - derive_sheet(with_level(c4, j, asi={"str": 2}), ref).max_hp == 4


def test_hp_per_level_uses_half_die_plus_one_plus_con(ref):
    c = build("wizard", species="elf")
    assert derive_sheet(c, ref).max_hp == 8 + 1
    c = build_level("wizard", 2, ref, species="elf")
    assert derive_sheet(c, ref).max_hp == 8 + 1 + (4 + 1 + 1)


# ---- class options
def test_rogue_expertise_at_6_and_bard_at_2_and_9(ref):
    rogue = build_level("rogue", 6, ref)
    s = derive_sheet(rogue, ref)
    assert [x.name for x in s.skills if x.expertise] == ["Arcana", "Athletics", "Insight"]
    assert validate(rogue, ref) == []
    assert ("levels[4].class_options.expertise", "expertise_count") in codes(
        validate(with_level(rogue, 4, class_options={"expertise": ["Insight"]}), ref))
    dup = with_level(rogue, 4, class_options={"expertise": ["Athletics", "Insight"]})
    assert ("levels[4].class_options.expertise", "duplicate") in codes(validate(dup, ref))
    nonprof = with_level(rogue, 4, class_options={"expertise": ["Insight", "Nature"]})
    assert ("levels[4].class_options.expertise", "expertise_not_proficient") in codes(validate(nonprof, ref))
    bard = build_level("bard", 9, ref)
    assert validate(bard, ref) == []
    assert bard.levels[0].class_options.expertise and bard.levels[7].class_options.expertise
    assert not bard.levels[3].class_options.expertise
    stray = with_level(bard, 3, class_options={"expertise": ["Insight"]})
    assert ("levels[3].class_options.expertise", "not_applicable") in codes(validate(stray, ref))


def test_ranger_expertise_and_fighting_styles_at_2(ref):
    for cls in ("paladin", "ranger"):
        c = build_level(cls, 2, ref)
        assert validate(c, ref) == [], cls
        assert "Dueling" in derive_sheet(c, ref).feats
        none = with_level(c, 0, class_options={})
        assert ("levels[0].class_options.other.fighting_style", "required") in codes(validate(none, ref))
        bad = with_level(c, 0, class_options={"other": {"fighting_style": K + "grappler"}})
        assert ("levels[0].class_options.other.fighting_style", "invalid_option") in codes(validate(bad, ref))
    f = build_level("fighter", 2, ref)
    extra = with_level(f, 0, class_options={"other": {"fighting_style": K + "dueling"}})
    assert ("levels[0].class_options.other.fighting_style", "not_applicable") in codes(validate(extra, ref))
    assert build_level("ranger", 2, ref).levels[0].class_options.expertise  # ranger Expertise at 2
    assert "Athletics" in [x.name for x in derive_sheet(build_level("ranger", 2, ref), ref).skills if x.expertise]


def test_warlock_invocations_per_level(ref):
    c = build_level("warlock", 18, ref)
    assert validate(c, ref) == []
    got = {1 + i + 1: len(lv.class_options.invocations) for i, lv in enumerate(c.levels) if lv.class_options.invocations}
    assert got == {2: 2, 5: 2, 7: 1, 9: 1, 12: 1, 15: 1, 18: 1}
    assert len(derive_sheet(c, ref).features[-1].text.split(", ")) == 10 or any(
        f.name == "Eldritch Invocations" and len(f.text.split(", ")) == 10 for f in derive_sheet(c, ref).features)
    two = with_level(c, 0, class_options={"invocations": ["Lifedrinker"]})
    assert ("levels[0].class_options.invocations", "invocation_count") in codes(validate(two, ref))
    again = with_level(c, 0, class_options={"invocations": ["Pact of the Tome", "Lifedrinker"]})
    assert ("levels[0].class_options.invocations", "duplicate") in codes(validate(again, ref))
    stray = with_level(c, 1, class_options={"invocations": ["Lifedrinker"]})
    assert ("levels[1].class_options.invocations", "not_applicable") in codes(validate(stray, ref))


def test_sorcerer_metamagic_counts(ref):
    c = build_level("sorcerer", 17, ref)
    assert validate(c, ref) == []
    got = {i + 2: len(lv.class_options.metamagic) for i, lv in enumerate(c.levels) if lv.class_options.metamagic}
    assert got == {2: 2, 10: 2, 17: 2}
    bad = with_level(c, 0, class_options={"metamagic": ["Careful Spell", "Nope"]})
    assert ("levels[0].class_options.metamagic", "invalid_option") in codes(validate(bad, ref))
    assert any(f.name == "Metamagic" for f in derive_sheet(c, ref).features)


def test_wizard_spellbook_and_prepared(ref):
    c = build_level("wizard", 3, ref)
    assert validate(c, ref) == []
    added = c.levels[0].class_options.other["spellbook"].split(",")
    assert len(added) == 2
    short = with_level(c, 0, class_options={"other": {"spellbook": added[0]}})
    assert ("levels[0].class_options.other.spellbook", "spell_count") in codes(validate(short, ref))
    outside = with_level(c, 0, new_spells=[f"{K}pool1_40"])
    assert ("levels[0].new_spells", "prepared_not_in_spellbook") in codes(validate(outside, ref))
    dup = with_level(c, 0, class_options={"other": {"spellbook": f"{K}spell1,{added[1]}"}})
    assert ("levels[0].class_options.other.spellbook", "spell_duplicate") in codes(validate(dup, ref))
    fighter = build_level("fighter", 2, ref)
    stray = with_level(fighter, 0, class_options={"other": {"spellbook": f"{K}spell1"}})
    assert ("levels[0].class_options.other.spellbook", "not_applicable") in codes(validate(stray, ref))


def test_new_spell_limits(ref):
    c = build_level("cleric", 4, ref)  # level 4: 2nd-level spells max
    assert validate(c, ref) == []
    too_high = with_level(c, 2, new_spells=[f"{K}pool5_1"])
    assert ("levels[2].new_spells", "spell_level") in codes(validate(too_high, ref))
    too_many = with_level(c, 0, new_cantrips=[f"{K}pool0_1"])
    assert ("levels[0].new_cantrips", "spell_count") in codes(validate(too_many, ref))
    off = with_level(c, 0, new_spells=[K + "offlist"])
    assert ("levels[0].new_spells", "spell_not_on_list") in codes(validate(off, ref))
    known = c.level_1_choices.prepared_spells[0]
    again = with_level(c, 0, new_spells=[known])
    assert ("levels[0].new_spells", "spell_duplicate") in codes(validate(again, ref))
    nothing = with_level(build_level("fighter", 2, ref), 0, new_spells=[f"{K}pool1_1"])
    assert ("levels[0].new_spells", "spell_count") in codes(validate(nothing, ref))


def test_level_entry_mismatch_and_too_many_levels(ref):
    c = build_level("fighter", 3, ref)
    assert ("levels[1].level", "level_mismatch") in codes(validate(with_level(c, 1, level=5), ref))
    many = c.model_copy(update={"levels": [LevelChoices(level=2)] * 20})
    assert ("levels", "too_many_levels") in codes(validate(many, ref))


# ---- pending_choices
def test_pending_at_levels_2_3_4_19(ref):
    p = pending_choices(build_level("wizard", 1, ref), ref)
    assert p.next_level == 2 and p.hp_gain == 4 + 1 + 1 + 1  # half die + 1, con +1, Dwarven Toughness
    assert (p.new_cantrips, p.new_spells, p.max_spell_level) == (0, 1, 1)
    assert p.class_options == ["spellbook"] and not p.needs_subclass and not p.asi_or_feat and not p.boon

    p = pending_choices(build_level("fighter", 2, ref), ref)
    assert p.next_level == 3 and p.needs_subclass and not p.asi_or_feat and p.class_options == []

    p = pending_choices(build_level("wizard", 3, ref), ref)
    assert p.next_level == 4 and p.asi_or_feat and not p.needs_subclass
    assert (p.new_cantrips, p.new_spells, p.max_spell_level) == (1, 1, 2)

    p = pending_choices(build_level("fighter", 18, ref), ref)
    assert p.next_level == 19 and p.boon and not p.asi_or_feat
    p = pending_choices(build_level("fighter", 19, ref), ref)
    assert p.next_level == 20 and not p.boon


def test_pending_hp_gain_reflects_con_and_species(ref):
    p = pending_choices(build("fighter", species="dwarf"), ref)
    assert p.hp_gain == 4 + 1 + 1 + 1  # half die + 1, con +1, Dwarven Toughness


def test_pending_class_options_per_level(ref):
    assert pending_choices(build_level("rogue", 5, ref), ref).class_options == ["expertise"]
    assert pending_choices(build_level("paladin", 1, ref), ref).class_options == ["fighting_style"]
    assert pending_choices(build_level("warlock", 1, ref), ref).class_options == ["invocations"]
    assert pending_choices(build_level("sorcerer", 1, ref), ref).class_options == ["metamagic"]
    assert pending_choices(build_level("fighter", 1, ref), ref).class_options == []


def test_pending_level_20_is_done(ref):
    p = pending_choices(build_level("fighter", 20, ref), ref)
    assert p.next_level is None and not p.class_options and p.hp_gain == 0


def test_level_1_pending_wins_until_level_1_is_complete(ref):
    c = build("wizard")
    incomplete = c.model_copy(update={"level_1_choices": c.level_1_choices.model_copy(update={"spellbook": []})})
    p = pending_choices(incomplete, ref)
    assert p.next_level is None and "spellbook" in p.class_options
