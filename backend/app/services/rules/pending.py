"""``pending_choices``: what a level-1 draft still needs (rendered by the wizard)."""

from __future__ import annotations

from app.services.rules.contracts import CharacterChoices, DraftChoices, PendingChoices
from app.services.rules.derive import Ref
from app.services.rules.tables import class_options as T
from app.services.rules.validate import _Ctx, level1_requirements


def pending_choices(character: CharacterChoices | DraftChoices, ref: Ref) -> PendingChoices:
    """What is still missing at level 1.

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

    return PendingChoices(
        next_level=None,
        new_cantrips=missing(l1.cantrips, req.cantrips),
        new_spells=missing(l1.prepared_spells, req.prepared),
        max_spell_level=req.max_spell_level,
        class_options=needs,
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
