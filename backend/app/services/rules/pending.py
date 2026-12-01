"""``pending_choices``: what a draft still needs at level 1, or what the next level asks for (level-up screen)."""

from __future__ import annotations

from app.services.rules.contracts import CharacterChoices, DraftChoices, LevelChoices, PendingChoices
from app.services.rules.derive import MissingRef, Ref, derive_sheet
from app.services.rules.tables import class_options as T
from app.services.rules.validate import _Ctx, level1_requirements, level_requirements


def pending_choices(character: CharacterChoices | DraftChoices, ref: Ref) -> PendingChoices:
    """What is still missing at level 1, or, once level 1 is complete, what the next level needs.

    Next-level mode (``next_level`` set, ``None`` at level 20): ``hp_gain``, ``needs_subclass``, ``asi_or_feat``,
    ``boon``, ``new_cantrips`` and ``new_spells`` (increase over the previous level), ``max_spell_level``, and
    ``class_options`` naming ``fighting_style``, ``expertise``, ``invocations``, ``metamagic`` or ``spellbook``.
    Existing ``levels`` are assumed complete.

    Level-1 mode:

    ``next_level`` is ``None`` (level 1 is not a level-up). ``new_cantrips`` and ``new_spells`` are the counts
    still to pick (prepared spells), ``max_spell_level`` is the highest level allowed, and ``class_options``
    names each missing level-1 field (``skills``, ``fighting_style``, ``divine_order``, ``primal_order``,
    ``expertise``, ``invocations``, ``spellbook``, ``origin_feat``, ``class_equipment``,
    ``background_equipment``). It is empty when the level-1 choices are complete.
    """
    cls = ref.classes.get(character.class_key) if character.class_key else None
    if cls is None:
        return PendingChoices()
    bg = ref.backgrounds.get(character.background_key) if character.background_key else None
    ctx = _Ctx(character, ref, False, cls, bg, None)
    req = level1_requirements(cls)
    l1, o = ctx.l1, ctx.opts

    def missing(chosen, needed: int) -> int:
        return max(0, needed - len(chosen or []))

    needs: list[str] = []
    if missing(l1.skills, req.skills):
        needs.append("skills")
    if bg is not None and bg.origin_feat and _origin_incomplete(ctx):
        needs.append("origin_feat")
    if req.fighting_style and not l1.fighting_style:
        needs.append("fighting_style")
    if req.divine_order and not o.divine_order:
        needs.append("divine_order")
    if req.primal_order and not o.primal_order:
        needs.append("primal_order")
    if missing(o.expertise, req.expertise):
        needs.append("expertise")
    if missing(o.invocations, req.invocations):
        needs.append("invocations")
    if missing(l1.spellbook, req.spellbook):
        needs.append("spellbook")
    if l1.class_equipment is None and cls.equipment_options:
        needs.append("class_equipment")
    if bg is not None and l1.background_equipment is None and bg.equipment_options:
        needs.append("background_equipment")

    result = PendingChoices(
        next_level=None,
        new_cantrips=missing(l1.cantrips, req.cantrips),
        new_spells=missing(l1.prepared_spells, req.prepared),
        max_spell_level=req.max_spell_level,
        class_options=needs,
    )
    if needs or result.new_cantrips or result.new_spells:
        return result
    return _next_level(character, ref, cls)


def _next_level(character: CharacterChoices | DraftChoices, ref: Ref, cls) -> PendingChoices:
    level = 1 + len(character.levels or [])
    if level >= 20:
        return PendingChoices()
    nxt = level + 1
    req = level_requirements(cls, nxt)
    hp_gain = max(1, (cls.hit_die or 0) // 2 + 1)
    if isinstance(character, CharacterChoices):
        try:
            grown = character.model_copy(update={"levels": [*character.levels, LevelChoices(level=nxt)]})
            hp_gain = derive_sheet(grown, ref).max_hp - derive_sheet(character, ref).max_hp
        except MissingRef:
            pass
    options = [
        name for name, on in (
            ("fighting_style", req.fighting_style), ("expertise", req.expertise),
            ("invocations", req.invocations), ("metamagic", req.metamagic), ("spellbook", req.spellbook),
        ) if on
    ]
    return PendingChoices(
        next_level=nxt,
        hp_gain=hp_gain,
        needs_subclass=req.subclass,
        asi_or_feat=req.asi_or_feat,
        boon=req.boon,
        new_cantrips=req.cantrips,
        new_spells=req.prepared,
        max_spell_level=req.max_spell_level,
        class_options=options,
    )


def _origin_incomplete(ctx: _Ctx) -> bool:
    feat = ctx.ref.feats.get(ctx.bg.origin_feat) if ctx.bg and ctx.bg.origin_feat else None
    o = ctx.origin
    if feat is None:
        return False
    if feat.name.startswith(T.MAGIC_INITIATE_FEAT):
        return not (o.spell_list and o.spellcasting_ability and o.spell and len(o.cantrips) >= T.MAGIC_INITIATE_CANTRIPS)
    if feat.name == T.SKILLED_FEAT:
        return len(o.skills_or_tools) < T.SKILLED_COUNT
    return False
