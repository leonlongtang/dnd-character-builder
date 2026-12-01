import pytest
from builders import CASTER_CLASSES, CLASSES, K, build

from app.services.rules.contracts import (
    CharacterChoices, DraftChoices, LevelChoices, DraftClassOptions, DraftLevel1Choices, DraftOriginFeatChoices,
    DraftSpeciesChoices,
)
from app.services.rules.pending import pending_choices
from app.services.rules.validate import level_requirements, validate


def codes(errors):
    return {(e.path, e.code) for e in errors}


def edit(c: CharacterChoices, **kw) -> CharacterChoices:
    return CharacterChoices.model_validate({**c.model_dump(), **kw})


def l1(c, **kw):
    return edit(c, level_1_choices={**c.level_1_choices.model_dump(), **kw})


def opts(c, **kw):
    d = c.level_1_choices.class_options.model_dump()
    d.update(kw)
    return l1(c, class_options=d)


@pytest.mark.parametrize("cls", list(CLASSES))
def test_complete_valid_character_per_class(cls, ref):
    assert validate(build(cls), ref) == []


@pytest.mark.parametrize("bg,species", [("acolyte", "elf"), ("crafter", "human"), ("soldier", "human")])
def test_valid_backgrounds_and_species(bg, species, ref):
    assert validate(build("fighter", bg, species), ref) == []


def test_every_error_has_path_and_code(ref):
    c = build("wizard", base_scores={"str": 99, "dex": 14, "con": 13, "int": 12, "wis": 10, "cha": 8})
    c = l1(c, skills=["Nope"], cantrips=[], class_equipment="Z")
    errs = validate(c, ref)
    assert errs and all(e.path and e.code and e.message for e in errs)


# ---- ability scores
def test_standard_array_valid_and_invalid(ref):
    c = build()
    assert validate(c, ref) == []
    bad = edit(c, base_scores={"str": 15, "dex": 15, "con": 13, "int": 12, "wis": 10, "cha": 8})
    assert ("base_scores.dex", "standard_array") in codes(validate(bad, ref))


def test_point_buy_valid_and_invalid(ref):
    ok = edit(build(), ability_method="point_buy",
              base_scores={"str": 15, "dex": 14, "con": 13, "int": 8, "wis": 8, "cha": 8})  # 9+7+5 = 21
    assert validate(ok, ref) == []
    full = edit(ok, base_scores={"str": 15, "dex": 15, "con": 15, "int": 8, "wis": 8, "cha": 8})  # 27
    assert validate(full, ref) == []
    over = edit(ok, base_scores={"str": 15, "dex": 15, "con": 15, "int": 9, "wis": 8, "cha": 8})  # 28
    assert ("base_scores", "point_buy_budget") in codes(validate(over, ref))
    rng = edit(ok, base_scores={"str": 16, "dex": 14, "con": 13, "int": 8, "wis": 8, "cha": 8})
    assert ("base_scores.str", "point_buy_range") in codes(validate(rng, ref))


# ---- background bonus
def test_background_bonus_shapes(ref):
    assert validate(edit(build(), background_bonus={"str": 1, "dex": 1, "con": 1}), ref) == []
    for bad in ({"str": 2, "dex": 2}, {"str": 3}, {"str": 2}, {"str": 1, "dex": 1}):
        assert ("background_bonus", "bonus_shape") in codes(validate(edit(build(), background_bonus=bad), ref)) or \
            any(e.code == "bonus_value" for e in validate(edit(build(), background_bonus=bad), ref))


def test_background_bonus_only_on_background_abilities(ref):
    errs = validate(edit(build(), background_bonus={"int": 2, "str": 1}), ref)
    assert ("background_bonus.int", "bonus_ability") in codes(errs)


def test_background_bonus_cap_20(ref):
    from app.services.rules.tables.class_options import SCORE_CAP
    c = edit(build(), ability_method="point_buy", base_scores={"str": 15, "dex": 8, "con": 8, "int": 8, "wis": 8, "cha": 8})
    assert validate(c, ref) == []  # 17 max, cap not reachable at level 1
    assert SCORE_CAP == 20


# ---- class skills
def test_class_skills(ref):
    assert ("level_1_choices.skills", "skill_count") in codes(validate(l1(build(), skills=["Athletics"]), ref))
    assert ("level_1_choices.skills", "skill_not_in_list") in codes(validate(l1(build(), skills=["Athletics", "Nature"]), ref))
    assert ("level_1_choices.skills", "skill_duplicate") in codes(validate(l1(build(), skills=["Athletics", "Athletics"]), ref))


# ---- species choices
def test_species_choices(ref):
    el = build("fighter", species="elf")
    assert validate(el, ref) == []
    assert ("species_choices.lineage", "invalid_option") in codes(
        validate(edit(el, species_choices={"lineage": "purple"}), ref))
    assert ("species_choices.lineage", "required") in codes(validate(edit(el, species_choices={}), ref))
    assert ("species_choices.spellcasting_ability", "required") in codes(
        validate(edit(el, species_choices={"lineage": "high_elf"}), ref))
    dw = build("fighter", species="dwarf")
    assert ("species_choices.lineage", "not_applicable") in codes(
        validate(edit(dw, species_choices={"lineage": "drow"}), ref))


def test_human_versatile_origin_feat(ref):
    h = build("fighter", species="human")
    assert validate(h, ref) == []
    gen = edit(h, species_choices={**h.species_choices.model_dump(), "origin_feat": K + "grappler"})
    assert ("species_choices.origin_feat", "invalid_option") in codes(validate(gen, ref))
    none = edit(h, species_choices={"size": "Medium", "skill": "Stealth"})
    assert ("species_choices.origin_feat", "required") in codes(validate(none, ref))
    badsize = edit(h, species_choices={**h.species_choices.model_dump(), "size": "Huge"})
    assert ("species_choices.size", "invalid_option") in codes(validate(badsize, ref))


# ---- origin feat sub-choices
def test_magic_initiate(ref):
    c = build("fighter", "acolyte")
    assert validate(c, ref) == []
    p = "level_1_choices.origin_feat_choices"

    def mi(**kw):
        d = c.level_1_choices.origin_feat_choices.model_dump()
        d.update(kw)
        return l1(c, origin_feat_choices=d)

    assert (f"{p}.spell_list", "invalid_option") in codes(validate(mi(spell_list=K + "fighter"), ref))
    assert (f"{p}.cantrips", "spell_count") in codes(validate(mi(cantrips=[K + "cantrip1"]), ref))
    assert (f"{p}.cantrips", "spell_level") in codes(validate(mi(cantrips=[K + "cantrip1", K + "spell1"]), ref))
    assert (f"{p}.cantrips", "spell_not_on_list") in codes(validate(mi(cantrips=[K + "cantrip1", K + "offcantrip"]), ref))
    assert (f"{p}.spell", "spell_level") in codes(validate(mi(spell=K + "big"), ref))
    assert (f"{p}.spell", "spell_not_on_list") in codes(validate(mi(spell=K + "offlist"), ref))
    assert (f"{p}.spellcasting_ability", "invalid_option") in codes(validate(mi(spellcasting_ability="str"), ref))


def test_skilled(ref):
    c = build("fighter", "crafter")
    assert validate(c, ref) == []
    p = "level_1_choices.origin_feat_choices.skills_or_tools"

    def sk(items):
        return l1(c, origin_feat_choices={"skills_or_tools": items})

    assert (p, "count") in codes(validate(sk(["Stealth", "Perception"]), ref))
    assert (p, "invalid_option") in codes(validate(sk(["Stealth", "Perception", "Basketry"]), ref))
    assert (p, "duplicate") in codes(validate(sk(["Stealth", "Stealth", "Perception"]), ref))


# ---- class options
def test_fighter_fighting_style(ref):
    c = build("fighter")
    assert ("level_1_choices.fighting_style", "required") in codes(validate(l1(c, fighting_style=None), ref))
    assert ("level_1_choices.fighting_style", "invalid_option") in codes(validate(l1(c, fighting_style=K + "grappler"), ref))
    w = build("wizard")
    assert ("level_1_choices.fighting_style", "not_applicable") in codes(validate(l1(w, fighting_style=K + "defense"), ref))


def test_cleric_divine_order_and_druid_primal_order(ref):
    cl = build("cleric")
    assert ("level_1_choices.class_options.divine_order", "required") in codes(validate(opts(cl, divine_order=None), ref))
    assert ("level_1_choices.class_options.divine_order", "invalid_option") in codes(validate(opts(cl, divine_order="warden"), ref))
    dr = build("druid")
    assert ("level_1_choices.class_options.primal_order", "required") in codes(validate(opts(dr, primal_order=None), ref))
    assert ("level_1_choices.class_options.primal_order", "invalid_option") in codes(validate(opts(dr, primal_order="protector"), ref))
    assert ("level_1_choices.class_options.divine_order", "not_applicable") in codes(
        validate(opts(build("druid"), divine_order="protector"), ref))


def test_rogue_expertise(ref):
    r = build("rogue")
    p = "level_1_choices.class_options.expertise"
    assert validate(opts(r, expertise=["Athletics", "Thieves' Tools"]), ref) == []
    assert (p, "expertise_count") in codes(validate(opts(r, expertise=["Athletics"]), ref))
    assert (p, "expertise_not_proficient") in codes(validate(opts(r, expertise=["Athletics", "Nature"]), ref))
    assert (p, "not_applicable") in codes(validate(opts(build("fighter"), expertise=["Athletics"]), ref))


def test_warlock_invocations(ref):
    w = build("warlock")
    p = "level_1_choices.class_options.invocations"
    assert (p, "invocation_count") in codes(validate(opts(w, invocations=[]), ref))
    assert (p, "invocation_count") in codes(validate(opts(w, invocations=["Pact of the Tome", "Lifedrinker"]), ref))
    assert (p, "invalid_option") in codes(validate(opts(w, invocations=["Fireball Fist"]), ref))
    assert (p, "not_applicable") in codes(validate(opts(build("fighter"), invocations=["Lifedrinker"]), ref))


def test_wizard_spellbook(ref):
    w = build("wizard")
    p = "level_1_choices.spellbook"
    assert (p, "spell_count") in codes(validate(l1(w, spellbook=[f"{K}spell{i}" for i in range(1, 6)]), ref))
    assert (p, "spell_level") in codes(validate(l1(w, spellbook=[f"{K}spell{i}" for i in range(1, 6)] + [K + "big"]), ref))
    assert (p, "spell_not_on_list") in codes(validate(l1(w, spellbook=[f"{K}spell{i}" for i in range(1, 6)] + [K + "offlist"]), ref))
    # prepared must come from the spellbook
    notbook = l1(w, prepared_spells=[f"{K}spell{i}" for i in (1, 2, 3, 7)])
    assert ("level_1_choices.prepared_spells", "prepared_not_in_spellbook") in codes(validate(notbook, ref))
    assert (p, "not_applicable") in codes(validate(l1(build("cleric"), spellbook=[K + "spell1"]), ref))


# ---- spell counts and levels
def test_cantrip_and_prepared_counts_and_max_level(ref):
    c = build("cleric")
    assert ("level_1_choices.cantrips", "spell_count") in codes(validate(l1(c, cantrips=[K + "cantrip1"]), ref))
    assert ("level_1_choices.prepared_spells", "spell_count") in codes(validate(l1(c, prepared_spells=[]), ref))
    assert ("level_1_choices.prepared_spells", "spell_level") in codes(
        validate(l1(c, prepared_spells=[K + "spell1", K + "spell2", K + "spell3", K + "big"]), ref))
    assert ("level_1_choices.cantrips", "spell_count") in codes(validate(l1(build("fighter"), cantrips=[K + "cantrip1"]), ref))
    assert ("level_1_choices.prepared_spells", "spell_not_on_list") in codes(
        validate(l1(c, prepared_spells=[K + "spell1", K + "spell2", K + "spell3", K + "offlist"]), ref))
    assert ("level_1_choices.cantrips", "spell_duplicate") in codes(
        validate(l1(c, cantrips=[K + "cantrip1"] * 3), ref))


# ---- equipment
def test_equipment_option_letters(ref):
    c = build()
    assert ("level_1_choices.class_equipment", "invalid_option") in codes(validate(l1(c, class_equipment="Z"), ref))
    assert ("level_1_choices.background_equipment", "invalid_option") in codes(validate(l1(c, background_equipment="B"), ref))
    assert ("level_1_choices.class_equipment", "required") in codes(validate(l1(c, class_equipment=None), ref))


def test_missing_refs(ref):
    errs = validate(edit(build(), class_key="srd-2024_ghost"), ref)
    assert ("class_key", "missing_ref") in codes(errs)


# ---- partial drafts
def test_empty_draft_has_no_errors(ref):
    assert validate(DraftChoices(), ref) == []


def test_partial_draft_only_reports_filled_fields(ref):
    d = DraftChoices(class_key=K + "wizard", level_1_choices=DraftLevel1Choices(skills=["Arcana"]))
    assert validate(d, ref) == []  # too few skills mid-pick is fine for a draft
    d2 = DraftChoices(class_key=K + "wizard", level_1_choices=DraftLevel1Choices(skills=["Arcana", "Athletics", "Stealth"]))
    assert codes(validate(d2, ref)) == {("level_1_choices.skills", "skill_count")}


def test_draft_scores_and_bonus(ref):
    assert validate(DraftChoices(ability_method="standard_array", base_scores={"str": 15}), ref) == []
    assert ("base_scores.str", "standard_array") in codes(
        validate(DraftChoices(ability_method="standard_array", base_scores={"str": 9}), ref))
    assert ("ability_method", "required") in codes(validate(DraftChoices(base_scores={"str": 15}), ref))
    assert validate(DraftChoices(background_key=K + "soldier", background_bonus={"str": 2}), ref) == []
    assert ("background_bonus.int", "bonus_ability") in codes(
        validate(DraftChoices(background_key=K + "soldier", background_bonus={"int": 2}), ref))


def test_draft_species_and_options(ref):
    d = DraftChoices(species_key=K + "elf", species_choices=DraftSpeciesChoices())
    assert validate(d, ref) == []
    d = DraftChoices(species_key=K + "elf", species_choices=DraftSpeciesChoices(lineage="nope"))
    assert ("species_choices.lineage", "invalid_option") in codes(validate(d, ref))
    d = DraftChoices(class_key=K + "cleric", level_1_choices=DraftLevel1Choices(
        class_options=DraftClassOptions(divine_order="bogus")))
    assert ("level_1_choices.class_options.divine_order", "invalid_option") in codes(validate(d, ref))
    d = DraftChoices(background_key=K + "acolyte", level_1_choices=DraftLevel1Choices(
        origin_feat_choices=DraftOriginFeatChoices(spell_list=K + "druid", cantrips=[K + "cantrip1"])))
    assert validate(d, ref) == []


def test_complete_character_missing_everything_reports_errors(ref):
    c = build("wizard", level_1_choices={})
    got = codes(validate(c, ref))
    assert ("level_1_choices.skills", "skill_count") in got or ("level_1_choices.skills", "required") in got
    assert ("level_1_choices.spellbook", "spell_count") in got


# ---- pending_choices
def test_pending_for_empty_and_unknown_class(ref):
    assert pending_choices(DraftChoices(), ref).class_options == []
    p = pending_choices(DraftChoices(class_key=K + "wizard", background_key=K + "acolyte"), ref)
    assert p.next_level is None
    assert p.new_cantrips == 3 and p.new_spells == 4 and p.max_spell_level == 1
    assert set(p.class_options) >= {"skills", "spellbook", "origin_feat", "class_equipment", "background_equipment"}


def test_pending_shrinks_as_choices_are_made(ref):
    d = DraftChoices(class_key=K + "cleric", level_1_choices=DraftLevel1Choices(
        skills=["Arcana", "Athletics"], cantrips=[K + "cantrip1"], class_equipment="A"))
    p = pending_choices(d, ref)
    assert p.new_cantrips == 2 and "skills" not in p.class_options and "class_equipment" not in p.class_options
    assert "divine_order" in p.class_options


@pytest.mark.parametrize("cls,expected", [("fighter", "fighting_style"), ("druid", "primal_order"),
                                          ("rogue", "expertise"), ("warlock", "invocations")])
def test_pending_class_options(cls, expected, ref):
    assert expected in pending_choices(DraftChoices(class_key=K + cls), ref).class_options


@pytest.mark.parametrize("cls", list(CLASSES))
def test_pending_empty_for_complete_character(cls, ref):
    p = pending_choices(build(cls), ref)
    req = level_requirements(ref.classes[K + cls], 2)
    expected = [
        name for name, on in (
            ("fighting_style", req.fighting_style), ("expertise", req.expertise),
            ("invocations", req.invocations), ("metamagic", req.metamagic), ("spellbook", req.spellbook),
        ) if on
    ]
    assert p.next_level == 2  # level 1 is complete, so pending describes level 2
    assert p.hp_gain > 0
    assert p.needs_subclass is False
    assert p.class_options == expected
    assert p.new_cantrips == req.cantrips and p.new_spells == req.prepared


def test_caster_list_sanity():
    assert "wizard" in CASTER_CLASSES and "fighter" not in CASTER_CLASSES


def test_level_2_character_with_subclass_key_rejected(ref):
    c = build("fighter")
    c = c.model_copy(update={"levels": [LevelChoices(level=2)], "subclass_key": K + "fighter-sub"})
    assert ("subclass_key", "subclass_level") in codes(validate(c, ref))
