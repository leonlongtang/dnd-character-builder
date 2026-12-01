"""``validate``: rule checks for levels 1-20, built from small per-section validators.

Accepts a full ``CharacterChoices`` (strict: everything required must be present) or a partial
``DraftChoices`` (only filled fields are checked, so the wizard can call preview on every step).
Every error carries a ``path`` that matches a contract field path (``level_1_choices.skills``).
"""

from __future__ import annotations

from dataclasses import dataclass

from app.services.rules.contracts import (
    CharacterChoices,
    DraftChoices,
    DraftClassOptions,
    DraftLevel1Choices,
    DraftOriginFeatChoices,
    DraftSpeciesChoices,
    RefBackground,
    RefClass,
    RefSpecies,
    RuleError,
)
from app.services.rules.derive import ABILITIES, SKILL_ABILITY, Ref
from app.services.rules.tables import class_options as T
from app.services.rules.tables.species import HUMAN_SIZES, SPECIES_OPTIONS

L1 = "level_1_choices"


def _err(path: str, code: str, message: str) -> RuleError:
    return RuleError(path=path, code=code, message=message)


@dataclass(frozen=True)
class Level1Requirements:
    """What a class asks for at level 1 (shared with ``pending_choices``)."""

    skills: int = 0
    cantrips: int = 0
    prepared: int = 0
    max_spell_level: int = 0
    spellbook: int = 0
    expertise: int = 0
    invocations: int = 0
    fighting_style: bool = False
    divine_order: bool = False
    primal_order: bool = False


def level1_requirements(cls: RefClass) -> Level1Requirements:
    def count(rows) -> int:
        return next((r.count for r in rows if r.level == 1), 0)

    row = next((r for r in cls.spell_slots if r.level == 1), None)
    max_level = max((i + 1 for i, n in enumerate(row.slots) if n > 0), default=0) if row else 0
    return Level1Requirements(
        skills=cls.skill_choice.count if cls.skill_choice else 0,
        cantrips=count(cls.cantrips),
        prepared=count(cls.prepared_spells),
        max_spell_level=max_level,
        spellbook=T.SPELLBOOK_AT_LEVEL_1.get(cls.name, 0),
        expertise=T.EXPERTISE_AT_LEVEL_1.get(cls.name, 0),
        invocations=T.INVOCATIONS_AT_LEVEL_1.get(cls.name, 0),
        fighting_style=cls.name in T.FIGHTING_STYLE_CLASSES,
        divine_order=cls.name == T.DIVINE_ORDER_CLASS,
        primal_order=cls.name == T.PRIMAL_ORDER_CLASS,
    )


@dataclass(frozen=True)
class LevelRequirements:
    """What a class asks for when levelling up to ``level`` (2..20). Shared with ``pending_choices``.

    Spell and option counts are the increase over the previous level, not totals.
    """

    level: int
    subclass: bool = False
    asi_or_feat: bool = False
    boon: bool = False
    cantrips: int = 0
    prepared: int = 0
    max_spell_level: int = 0
    spellbook: int = 0
    expertise: int = 0
    invocations: int = 0
    metamagic: int = 0
    fighting_style: bool = False


def _count_at(rows, level: int) -> int:
    best = max((r.level for r in rows if r.level <= level), default=None)
    return 0 if best is None else next(r.count for r in rows if r.level == best)


def _max_spell_level(cls: RefClass, level: int) -> int:
    best = max((r.level for r in cls.spell_slots if r.level <= level), default=None)
    if best is None:
        return 0
    row = next(r for r in cls.spell_slots if r.level == best)
    return max((i + 1 for i, n in enumerate(row.slots) if n > 0), default=0)


def level_requirements(cls: RefClass, level: int) -> LevelRequirements:
    def grow(rows) -> int:
        return max(0, _count_at(rows, level) - _count_at(rows, level - 1))

    def step(table: dict[str, dict[int, int]]) -> int:
        t = table.get(cls.name, {})
        return max(0, T.total_at(t, level) - T.total_at(t, level - 1))

    return LevelRequirements(
        level=level,
        subclass=level == T.SUBCLASS_LEVEL,
        asi_or_feat=level in cls.feat_levels and level != T.BOON_LEVEL,
        boon=level == T.BOON_LEVEL,
        cantrips=grow(cls.cantrips),
        prepared=grow(cls.prepared_spells),
        max_spell_level=_max_spell_level(cls, level),
        spellbook=T.SPELLBOOK_PER_LEVEL.get(cls.name, 0),
        expertise=T.EXPERTISE_AT_LEVEL.get(cls.name, {}).get(level, 0),
        invocations=step(T.INVOCATIONS_BY_LEVEL),
        metamagic=step(T.METAMAGIC_BY_LEVEL),
        fighting_style=T.FIGHTING_STYLE_AT_LEVEL.get(cls.name) == level,
    )


@dataclass
class _Ctx:
    c: CharacterChoices | DraftChoices
    ref: Ref
    strict: bool
    cls: RefClass | None
    bg: RefBackground | None
    species: RefSpecies | None

    @property
    def l1(self) -> DraftLevel1Choices:
        return self.c.level_1_choices or DraftLevel1Choices()  # type: ignore[return-value]

    @property
    def opts(self) -> DraftClassOptions:
        return self.l1.class_options or DraftClassOptions()

    @property
    def origin(self) -> DraftOriginFeatChoices:
        return self.l1.origin_feat_choices or DraftOriginFeatChoices()

    @property
    def levels(self) -> list:
        return list(self.c.levels or [])

    @property
    def sc(self) -> DraftSpeciesChoices:
        return self.c.species_choices or DraftSpeciesChoices()  # type: ignore[return-value]


# ---------------------------------------------------------------- per-section validators


def _refs(ctx: _Ctx) -> list[RuleError]:
    out: list[RuleError] = []
    for path, kind, key in (
        ("class_key", "classes", ctx.c.class_key),
        ("background_key", "backgrounds", ctx.c.background_key),
        ("species_key", "species", ctx.c.species_key),
    ):
        if key is None:
            if ctx.strict:
                out.append(_err(path, "required", f"{path} is required."))
        elif key not in getattr(ctx.ref, kind):
            out.append(_err(path, "missing_ref", f"Unknown reference key '{key}'."))
    return out


def _ability_scores(ctx: _Ctx) -> list[RuleError]:
    c = ctx.c
    out: list[RuleError] = []
    scores = c.base_scores
    if c.ability_method is None:
        if scores or ctx.strict:
            out.append(_err("ability_method", "required", "Choose an ability score method."))
        return out
    if scores is None:
        if ctx.strict:
            out.append(_err("base_scores", "required", "Assign ability scores."))
        return out
    if ctx.strict and set(scores) != set(ABILITIES):
        out.append(_err("base_scores", "scores_incomplete", "Assign a score to all six abilities."))
    if c.ability_method == "standard_array":
        pool = list(T.STANDARD_ARRAY)
        for ab, v in scores.items():
            if v in pool:
                pool.remove(v)
            else:
                out.append(_err(f"base_scores.{ab}", "standard_array", f"{v} is not an available standard array value."))
    else:
        total = 0
        for ab, v in scores.items():
            if v not in T.POINT_BUY_COST:
                out.append(_err(f"base_scores.{ab}", "point_buy_range", "Point buy scores must be 8 to 15."))
            else:
                total += T.POINT_BUY_COST[v]
        if total > T.POINT_BUY_BUDGET:
            out.append(_err("base_scores", "point_buy_budget", f"Point buy costs {total}; the budget is {T.POINT_BUY_BUDGET}."))
    return out


def _background_bonus(ctx: _Ctx) -> list[RuleError]:
    bonus = ctx.c.background_bonus
    out: list[RuleError] = []
    if bonus is None:
        if ctx.strict:
            out.append(_err("background_bonus", "required", "Choose a background ability bonus (+2/+1 or +1/+1/+1)."))
        return out
    allowed = set(ctx.bg.abilities) if ctx.bg else set(ABILITIES)
    for ab, v in bonus.items():
        if ab not in allowed:
            out.append(_err(f"background_bonus.{ab}", "bonus_ability", f"{ab} is not one of the background's abilities."))
        if v not in (1, 2):
            out.append(_err(f"background_bonus.{ab}", "bonus_value", "Each bonus must be +1 or +2."))
    values = sorted(bonus.values(), reverse=True)
    if all(v in (1, 2) for v in values):
        valid_partial = values.count(2) <= 1 and sum(values) <= 3
        if ctx.strict:
            if values not in ([2, 1], [1, 1, 1]):
                out.append(_err("background_bonus", "bonus_shape", "The bonus must be +2/+1 or +1/+1/+1."))
        elif not valid_partial:
            out.append(_err("background_bonus", "bonus_shape", "The bonus must be +2/+1 or +1/+1/+1."))
    if ctx.c.base_scores:
        for ab, v in bonus.items():
            if ctx.c.base_scores.get(ab, 0) + v > T.SCORE_CAP:
                out.append(_err(f"background_bonus.{ab}", "score_cap", f"{ab} cannot exceed {T.SCORE_CAP}."))
    return out


def _skills(ctx: _Ctx) -> list[RuleError]:
    skills = ctx.l1.skills
    out: list[RuleError] = []
    if skills is None:
        if ctx.strict:
            out.append(_err(f"{L1}.skills", "required", "Choose class skills."))
        return out
    if len(set(skills)) != len(skills):
        out.append(_err(f"{L1}.skills", "skill_duplicate", "Skills must be different."))
    if ctx.cls is None or ctx.cls.skill_choice is None:
        return out
    ch = ctx.cls.skill_choice
    for s in skills:
        if s not in ch.options:
            out.append(_err(f"{L1}.skills", "skill_not_in_list", f"{s} is not on the class skill list."))
    if len(skills) > ch.count or (ctx.strict and len(skills) != ch.count):
        out.append(_err(f"{L1}.skills", "skill_count", f"Choose exactly {ch.count} skills."))
    return out


def _species_choices(ctx: _Ctx) -> list[RuleError]:
    sp, sc = ctx.species, ctx.sc
    out: list[RuleError] = []
    if sp is None:
        return out
    base = "species_choices"
    option_field = None
    if sp.name in SPECIES_OPTIONS:
        option_field, options = SPECIES_OPTIONS[sp.name]
        value = getattr(sc, option_field)
        if value is None:
            if ctx.strict:
                out.append(_err(f"{base}.{option_field}", "required", f"Choose a {option_field} for {sp.name}."))
        elif value not in options:
            out.append(_err(f"{base}.{option_field}", "invalid_option", f"'{value}' is not a {sp.name} {option_field}."))
        elif options[value].spells:
            if sc.spellcasting_ability is None:
                if ctx.strict:
                    out.append(_err(f"{base}.spellcasting_ability", "required", "Choose Intelligence, Wisdom or Charisma."))
            elif sc.spellcasting_ability not in T.SPELLCASTING_ABILITIES:
                out.append(_err(f"{base}.spellcasting_ability", "invalid_option", "Choose Intelligence, Wisdom or Charisma."))
    for f in ("lineage", "ancestry", "legacy"):
        if f != option_field and getattr(sc, f) is not None:
            out.append(_err(f"{base}.{f}", "not_applicable", f"{sp.name} has no {f}."))
    is_human = sp.name == "Human"
    if is_human:
        if sc.size is None:
            if ctx.strict:
                out.append(_err(f"{base}.size", "required", "Choose Medium or Small."))
        elif sc.size not in HUMAN_SIZES:
            out.append(_err(f"{base}.size", "invalid_option", "Choose Medium or Small."))
        if sc.skill is None:
            if ctx.strict:
                out.append(_err(f"{base}.skill", "required", "Choose a Skillful skill."))
        elif sc.skill not in SKILL_ABILITY:
            out.append(_err(f"{base}.skill", "invalid_option", f"'{sc.skill}' is not a skill."))
        if sc.origin_feat is None:
            if ctx.strict:
                out.append(_err(f"{base}.origin_feat", "required", "Choose a Versatile origin feat."))
        else:
            feat = ctx.ref.feats.get(sc.origin_feat)
            if feat is None:
                out.append(_err(f"{base}.origin_feat", "missing_ref", f"Unknown reference key '{sc.origin_feat}'."))
            elif feat.type != "origin":
                out.append(_err(f"{base}.origin_feat", "invalid_option", "Versatile needs an origin feat."))
    else:
        for f in ("size", "skill", "origin_feat"):
            if getattr(sc, f) is not None:
                out.append(_err(f"{base}.{f}", "not_applicable", f"{sp.name} has no {f}."))
    return out


def _origin_feat_choices(ctx: _Ctx) -> list[RuleError]:
    out: list[RuleError] = []
    if ctx.bg is None:
        return out
    feat = ctx.ref.feats.get(ctx.bg.origin_feat) if ctx.bg.origin_feat else None
    name = feat.name if feat else ""
    p = f"{L1}.origin_feat_choices"
    o = ctx.origin
    if name.startswith(T.MAGIC_INITIATE_FEAT):
        out += _magic_initiate(ctx, p, o)
    else:
        for f in ("spell_list", "spell", "spellcasting_ability"):
            if getattr(o, f) is not None:
                out.append(_err(f"{p}.{f}", "not_applicable", f"{name or 'This feat'} has no {f}."))
        if o.cantrips:
            out.append(_err(f"{p}.cantrips", "not_applicable", f"{name or 'This feat'} has no cantrips."))
    if name == T.SKILLED_FEAT:
        items = o.skills_or_tools
        for i in items:
            if i not in SKILL_ABILITY and i not in T.TOOL_NAMES:
                out.append(_err(f"{p}.skills_or_tools", "invalid_option", f"'{i}' is not a skill or tool."))
        if len(set(items)) != len(items):
            out.append(_err(f"{p}.skills_or_tools", "duplicate", "Choose different skills or tools."))
        if len(items) > T.SKILLED_COUNT or (ctx.strict and len(items) != T.SKILLED_COUNT):
            out.append(_err(f"{p}.skills_or_tools", "count", f"Choose exactly {T.SKILLED_COUNT} skills or tools."))
    elif o.skills_or_tools:
        out.append(_err(f"{p}.skills_or_tools", "not_applicable", f"{name or 'This feat'} grants no skills or tools."))
    return out


def _magic_initiate(ctx: _Ctx, p: str, o: DraftOriginFeatChoices) -> list[RuleError]:
    out: list[RuleError] = []
    if o.spell_list is None:
        if ctx.strict:
            out.append(_err(f"{p}.spell_list", "required", "Choose Cleric, Druid or Wizard."))
    elif o.spell_list not in T.MAGIC_INITIATE_LISTS:
        out.append(_err(f"{p}.spell_list", "invalid_option", "Choose Cleric, Druid or Wizard."))
    if o.spellcasting_ability is None:
        if ctx.strict:
            out.append(_err(f"{p}.spellcasting_ability", "required", "Choose Intelligence, Wisdom or Charisma."))
    elif o.spellcasting_ability not in T.SPELLCASTING_ABILITIES:
        out.append(_err(f"{p}.spellcasting_ability", "invalid_option", "Choose Intelligence, Wisdom or Charisma."))
    list_key = o.spell_list if o.spell_list in T.MAGIC_INITIATE_LISTS else None
    out += _spell_picks(ctx, f"{p}.cantrips", o.cantrips, 0, 0, list_key, T.MAGIC_INITIATE_CANTRIPS, "cantrips")
    spell = [o.spell] if o.spell else []
    out += _spell_picks(ctx, f"{p}.spell", spell, 1, 1, list_key, 1, "level-1 spell")
    return out


def _spell_picks(
    ctx: _Ctx, path: str, keys: list[str], min_level: int, max_level: int, class_key: str | None,
    count: int | None, label: str, unique: bool = True,
) -> list[RuleError]:
    """Check picked spells exist, are on ``class_key``'s list, in the level range, unique, and ``count`` long."""
    out: list[RuleError] = []
    if unique and len(set(keys)) != len(keys):
        out.append(_err(path, "spell_duplicate", f"Choose different {label}."))
    for k in keys:
        spell = ctx.ref.spells.get(k)
        if spell is None:
            out.append(_err(path, "missing_ref", f"Unknown reference key '{k}'."))
            continue
        if not min_level <= spell.level <= max_level:
            out.append(_err(path, "spell_level", f"{spell.name} is not an allowed spell level for {label}."))
        if class_key is not None and class_key not in spell.class_keys:
            out.append(_err(path, "spell_not_on_list", f"{spell.name} is not on the class spell list."))
    if count is not None and (len(keys) > count or (ctx.strict and len(keys) != count)):
        out.append(_err(path, "spell_count", f"Choose exactly {count} {label}."))
    return out


def _class_options(ctx: _Ctx) -> list[RuleError]:
    out: list[RuleError] = []
    if ctx.cls is None:
        return out
    req = level1_requirements(ctx.cls)
    l1, o = ctx.l1, ctx.opts
    p = f"{L1}.class_options"

    # Fighting Style (a Fighting Style feat)
    if req.fighting_style:
        if l1.fighting_style is None:
            if ctx.strict:
                out.append(_err(f"{L1}.fighting_style", "required", "Choose a Fighting Style feat."))
        else:
            feat = ctx.ref.feats.get(l1.fighting_style)
            if feat is None:
                out.append(_err(f"{L1}.fighting_style", "missing_ref", f"Unknown reference key '{l1.fighting_style}'."))
            elif feat.type != "fighting_style":
                out.append(_err(f"{L1}.fighting_style", "invalid_option", "Choose a Fighting Style feat."))
    elif l1.fighting_style is not None:
        out.append(_err(f"{L1}.fighting_style", "not_applicable", f"{ctx.cls.name} has no Fighting Style at level 1."))

    # Divine / Primal Order
    for needed, field_, options in (
        (req.divine_order, "divine_order", T.DIVINE_ORDERS),
        (req.primal_order, "primal_order", T.PRIMAL_ORDERS),
    ):
        value = getattr(o, field_)
        if not needed:
            if value is not None:
                out.append(_err(f"{p}.{field_}", "not_applicable", f"{ctx.cls.name} has no {field_.replace('_', ' ')}."))
        elif value is None:
            if ctx.strict:
                out.append(_err(f"{p}.{field_}", "required", f"Choose a {field_.replace('_', ' ')}."))
        elif value not in options:
            out.append(_err(f"{p}.{field_}", "invalid_option", f"Choose one of: {', '.join(options)}."))

    # Expertise
    if req.expertise:
        proficient = set(l1.skills or []) | set(ctx.bg.skills if ctx.bg else [])
        if ctx.sc.skill:
            proficient.add(ctx.sc.skill)
        if ctx.origin.skills_or_tools:
            proficient |= set(ctx.origin.skills_or_tools)
        proficient |= set(T.EXPERTISE_EXTRA)
        for s in o.expertise:
            if s not in proficient:
                out.append(_err(f"{p}.expertise", "expertise_not_proficient", f"Expertise needs a proficiency: {s}."))
        if len(set(o.expertise)) != len(o.expertise):
            out.append(_err(f"{p}.expertise", "duplicate", "Choose different expertise skills."))
        if len(o.expertise) > req.expertise or (ctx.strict and len(o.expertise) != req.expertise):
            out.append(_err(f"{p}.expertise", "expertise_count", f"Choose exactly {req.expertise} for Expertise."))
    elif o.expertise:
        out.append(_err(f"{p}.expertise", "not_applicable", f"{ctx.cls.name} has no Expertise at level 1."))

    # Eldritch Invocations
    if req.invocations:
        names = o.invocations
        for n in names:
            if n not in T.INVOCATION_NAMES:
                out.append(_err(f"{p}.invocations", "invalid_option", f"'{n}' is not an Eldritch Invocation."))
        if len(set(names)) != len(names):
            out.append(_err(f"{p}.invocations", "duplicate", "Choose different invocations."))
        if len(names) > req.invocations or (ctx.strict and len(names) != req.invocations):
            out.append(_err(f"{p}.invocations", "invocation_count", f"Choose exactly {req.invocations} invocation(s)."))
    elif o.invocations:
        out.append(_err(f"{p}.invocations", "not_applicable", f"{ctx.cls.name} has no invocations at level 1."))
    return out


def _spells(ctx: _Ctx) -> list[RuleError]:
    out: list[RuleError] = []
    if ctx.cls is None:
        return out
    cls, l1 = ctx.cls, ctx.l1
    req = level1_requirements(cls)
    key = cls.key
    cantrips, prepared, book = l1.cantrips or [], l1.prepared_spells or [], l1.spellbook or []

    out += _spell_picks(ctx, f"{L1}.cantrips", cantrips, 0, 0, key, req.cantrips, "cantrips")
    if req.spellbook:
        out += _spell_picks(ctx, f"{L1}.spellbook", book, 1, req.max_spell_level, key, req.spellbook, "spellbook spells")
        out += _spell_picks(ctx, f"{L1}.prepared_spells", prepared, 1, req.max_spell_level, key, req.prepared, "prepared spells")
        for k in prepared:
            if k not in book:
                out.append(_err(f"{L1}.prepared_spells", "prepared_not_in_spellbook", "Prepared spells must come from the spellbook."))
                break
    else:
        out += _spell_picks(ctx, f"{L1}.prepared_spells", prepared, 1, req.max_spell_level, key, req.prepared, "prepared spells")
        if book:
            out.append(_err(f"{L1}.spellbook", "not_applicable", f"{cls.name} has no spellbook."))
    return out


def _equipment(ctx: _Ctx) -> list[RuleError]:
    out: list[RuleError] = []
    for path, source, letter in (
        (f"{L1}.class_equipment", ctx.cls, ctx.l1.class_equipment),
        (f"{L1}.background_equipment", ctx.bg, ctx.l1.background_equipment),
    ):
        if source is None:
            continue
        letters = [o.letter for o in source.equipment_options]
        if letter is None:
            if ctx.strict and letters:
                out.append(_err(path, "required", f"Choose an equipment option: {', '.join(letters)}."))
        elif letter not in letters:
            out.append(_err(path, "invalid_option", f"Option '{letter}' does not exist."))
    return out


def _asi_shape(asi: dict, path: str) -> list[RuleError]:
    vals = sorted(asi.values(), reverse=True)
    if vals in ([2], [1, 1]):
        return []
    return [_err(path, "asi_shape", "An ASI is +2 to one ability or +1 to two abilities.")]


def _levels(ctx: _Ctx) -> list[RuleError]:
    out: list[RuleError] = []
    levels = ctx.levels
    if len(levels) > 19:
        out.append(_err("levels", "too_many_levels", "A character cannot go past level 20."))
        levels = levels[:19]
    cls = ctx.cls
    if cls is None:
        return out
    subclass_key = ctx.c.subclass_key
    if len(levels) < 2 and subclass_key is not None:
        out.append(_err("subclass_key", "subclass_level", f"A subclass is chosen at level {T.SUBCLASS_LEVEL}."))

    base, bonus = ctx.c.base_scores, ctx.c.background_bonus or {}
    scores = {a: min(T.ASI_CAP, base.get(a, 10) + bonus.get(a, 0)) for a in ABILITIES} if base else None
    l1, o1 = ctx.l1, ctx.opts
    known_cantrips = set(l1.cantrips or [])
    known_prepared = set(l1.prepared_spells or [])
    book = list(l1.spellbook or [])
    known_expertise = set(o1.expertise or [])
    known_invocations = set(o1.invocations or [])
    known_metamagic = set(o1.metamagic or [])
    proficient = set(l1.skills or []) | set(ctx.bg.skills if ctx.bg else []) | set(T.EXPERTISE_EXTRA)
    if ctx.sc.skill:
        proficient.add(ctx.sc.skill)
    proficient |= set(ctx.origin.skills_or_tools or [])

    for i, lv in enumerate(levels):
        level = i + 2
        p = f"levels[{i}]"
        req = level_requirements(cls, level)
        o = lv.class_options or DraftClassOptions()
        other = dict(o.other or {})
        if lv.level is not None and lv.level != level:
            out.append(_err(f"{p}.level", "level_mismatch", f"Entry {i} must be level {level}."))

        # subclass
        if req.subclass:
            sub = lv.subclass
            if sub is None:
                if ctx.strict:
                    out.append(_err(f"{p}.subclass", "required", f"Choose a subclass at level {level}."))
            elif sub not in ctx.ref.classes:
                out.append(_err(f"{p}.subclass", "missing_ref", f"Unknown reference key '{sub}'."))
            elif ctx.ref.classes[sub].subclass_of != cls.key:
                out.append(_err(f"{p}.subclass", "subclass_wrong_class", f"That is not a {cls.name} subclass."))
            elif subclass_key is not None and subclass_key != sub:
                out.append(_err("subclass_key", "subclass_mismatch", "subclass_key must match the level 3 subclass."))
            elif subclass_key is None and ctx.strict:
                out.append(_err("subclass_key", "subclass_mismatch", "subclass_key must match the level 3 subclass."))
        elif lv.subclass is not None:
            out.append(_err(f"{p}.subclass", "subclass_level", f"A subclass is chosen at level {T.SUBCLASS_LEVEL}."))

        # ASI / feat / boon
        feat = ctx.ref.feats.get(lv.feat) if lv.feat else None
        if req.asi_or_feat:
            if lv.feat is None and not lv.asi:
                if ctx.strict:
                    out.append(_err(f"{p}.asi", "required", "Choose an Ability Score Improvement or a feat."))
            elif lv.feat is not None:
                if feat is None:
                    out.append(_err(f"{p}.feat", "missing_ref", f"Unknown reference key '{lv.feat}'."))
                elif feat.type != "general":
                    out.append(_err(f"{p}.feat", "invalid_option", "Choose a General feat."))
                elif feat.name == T.GRAPPLER_FEAT:
                    a = lv.asi or {}
                    if len(a) != 1 or list(a.values()) != [1] or next(iter(a)) not in T.GRAPPLER_ABILITIES:
                        out.append(_err(f"{p}.asi", "grappler_asi", "Grappler adds +1 to Strength or Dexterity."))
                elif lv.asi:
                    out.append(_err(f"{p}.asi", "asi_with_feat", "Choose an ASI or a feat, not both."))
            else:
                out += _asi_shape(lv.asi, f"{p}.asi")
        else:
            if lv.feat is not None:
                out.append(_err(f"{p}.feat", "not_applicable", f"{cls.name} gets no feat at level {level}."))
            if lv.asi and not req.boon:
                out.append(_err(f"{p}.asi", "not_applicable", f"{cls.name} gets no ASI at level {level}."))
        if req.boon:
            boon = ctx.ref.feats.get(lv.boon) if lv.boon else None
            if lv.boon is None:
                if ctx.strict:
                    out.append(_err(f"{p}.boon", "required", "Choose an Epic Boon."))
            elif boon is None:
                out.append(_err(f"{p}.boon", "missing_ref", f"Unknown reference key '{lv.boon}'."))
            elif boon.type != "epic_boon":
                out.append(_err(f"{p}.boon", "invalid_option", "Choose an Epic Boon feat."))
            if lv.asi:
                a = lv.asi
                if len(a) != 1 or list(a.values()) != [1]:
                    out.append(_err(f"{p}.asi", "boon_asi", "An Epic Boon adds +1 to one ability."))
        elif lv.boon is not None:
            out.append(_err(f"{p}.boon", "not_applicable", f"Epic Boons are chosen at level {T.BOON_LEVEL}."))
        if lv.asi and scores is not None:
            cap = T.BOON_CAP if req.boon else T.ASI_CAP
            for ab, v in lv.asi.items():
                if scores[ab] + v > cap:
                    out.append(_err(f"{p}.asi.{ab}", "score_cap", f"{ab} cannot exceed {cap}."))
                scores[ab] = min(cap, scores[ab] + v)

        # spells
        key = cls.key
        new_cantrips, new_spells = lv.new_cantrips or [], lv.new_spells or []
        out += _spell_picks(ctx, f"{p}.new_cantrips", new_cantrips, 0, 0, key, req.cantrips, "cantrips")
        out += _spell_picks(ctx, f"{p}.new_spells", new_spells, 1, req.max_spell_level, key, req.prepared, "prepared spells")
        if any(k in known_cantrips for k in new_cantrips):
            out.append(_err(f"{p}.new_cantrips", "spell_duplicate", "You already know one of those cantrips."))
        if any(k in known_prepared for k in new_spells):
            out.append(_err(f"{p}.new_spells", "spell_duplicate", "You already prepared one of those spells."))
        known_cantrips |= set(new_cantrips)
        added = [k for k in other.pop(T.OTHER_SPELLBOOK, "").split(",") if k]
        if req.spellbook:
            out += _spell_picks(ctx, f"{p}.class_options.other.{T.OTHER_SPELLBOOK}", added, 1, req.max_spell_level,
                                key, req.spellbook, "spellbook spells")
            if any(k in book for k in added):
                out.append(_err(f"{p}.class_options.other.{T.OTHER_SPELLBOOK}", "spell_duplicate",
                                "Those spells are already in the spellbook."))
            book += added
            if any(k not in book for k in new_spells):
                out.append(_err(f"{p}.new_spells", "prepared_not_in_spellbook", "Prepared spells must come from the spellbook."))
        elif added:
            out.append(_err(f"{p}.class_options.other.{T.OTHER_SPELLBOOK}", "not_applicable", f"{cls.name} has no spellbook."))
        known_prepared |= set(new_spells)

        # class options
        fs = other.pop(T.OTHER_FIGHTING_STYLE, None)
        fp = f"{p}.class_options.other.{T.OTHER_FIGHTING_STYLE}"
        if req.fighting_style:
            style = ctx.ref.feats.get(fs) if fs else None
            if fs is None:
                if ctx.strict:
                    out.append(_err(fp, "required", "Choose a Fighting Style feat."))
            elif style is None:
                out.append(_err(fp, "missing_ref", f"Unknown reference key '{fs}'."))
            elif style.type != "fighting_style":
                out.append(_err(fp, "invalid_option", "Choose a Fighting Style feat."))
        elif fs is not None:
            out.append(_err(fp, "not_applicable", f"{cls.name} gets no Fighting Style at level {level}."))
        for extra in other:
            out.append(_err(f"{p}.class_options.other.{extra}", "not_applicable", f"Unknown option '{extra}'."))

        ep = f"{p}.class_options.expertise"
        picks = o.expertise or []
        if req.expertise:
            for sk in picks:
                if sk not in proficient:
                    out.append(_err(ep, "expertise_not_proficient", f"Expertise needs a proficiency: {sk}."))
                if sk in known_expertise:
                    out.append(_err(ep, "duplicate", f"{sk} already has Expertise."))
            if len(set(picks)) != len(picks):
                out.append(_err(ep, "duplicate", "Choose different expertise skills."))
            if len(picks) > req.expertise or (ctx.strict and len(picks) != req.expertise):
                out.append(_err(ep, "expertise_count", f"Choose exactly {req.expertise} for Expertise."))
        elif picks:
            out.append(_err(ep, "not_applicable", f"{cls.name} gets no Expertise at level {level}."))
        known_expertise |= set(picks)

        for field_, needed, names, known, code in (
            ("invocations", req.invocations, T.INVOCATION_NAMES, known_invocations, "invocation_count"),
            ("metamagic", req.metamagic, T.METAMAGIC_NAMES, known_metamagic, "metamagic_count"),
        ):
            vals = getattr(o, field_) or []
            fp2 = f"{p}.class_options.{field_}"
            if needed:
                for v in vals:
                    if v not in names:
                        out.append(_err(fp2, "invalid_option", f"'{v}' is not a valid {field_} option."))
                    elif v in known:
                        out.append(_err(fp2, "duplicate", f"{v} is already known."))
                if len(set(vals)) != len(vals):
                    out.append(_err(fp2, "duplicate", f"Choose different {field_}."))
                if len(vals) > needed or (ctx.strict and len(vals) != needed):
                    out.append(_err(fp2, code, f"Choose exactly {needed} new {field_}."))
            elif vals:
                out.append(_err(fp2, "not_applicable", f"{cls.name} gets no new {field_} at level {level}."))
            known |= set(vals)
    return out


VALIDATORS = (
    _ability_scores, _background_bonus, _skills, _species_choices, _origin_feat_choices,
    _class_options, _spells, _equipment, _levels,
)


def validate(character: CharacterChoices | DraftChoices, ref: Ref) -> list[RuleError]:
    """Return every rule violation as a ``RuleError`` (empty list: valid). Covers levels 1-20."""
    ctx = _Ctx(
        c=character,
        ref=ref,
        strict=isinstance(character, CharacterChoices),
        cls=ref.classes.get(character.class_key) if character.class_key else None,
        bg=ref.backgrounds.get(character.background_key) if character.background_key else None,
        species=ref.species.get(character.species_key) if character.species_key else None,
    )
    errors = _refs(ctx)
    for v in VALIDATORS:
        errors += v(ctx)
    return errors
