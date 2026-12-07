"""Starting equipment of a saved character: the chosen option letters resolved through the equipment table."""

from uuid import UUID

from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import models
from app.services.character import NotFound
from app.services.rules import contracts as c
from app.services.rules.tables import equipment as T


async def _items(session: AsyncSession, keys: set[str]) -> dict[str, c.RefItem]:
    if not keys:
        return {}
    rows = (await session.scalars(select(models.RefItem).where(models.RefItem.key.in_(keys)))).all()
    out: dict[str, c.RefItem] = {}
    for r in rows:
        try:
            out[r.key] = c.RefItem.model_validate(r.data)
        except ValidationError:  # a row seeded before the full item contract: keep the name only
            continue
    return out


def _rows(grants, source: str, pack: str | None, items: dict[str, c.RefItem]) -> list[c.EquipmentItem]:
    out: list[c.EquipmentItem] = []
    for g in grants:
        if g.key in T.PACK_CONTENTS and pack is None:
            out += _rows(T.PACK_CONTENTS[g.key], source, g.name, items)
            continue
        ref = items.get(g.key) if g.key else None
        fields = (
            {k: getattr(ref, k) for k in ("key", "desc", "category", "cost_gp", "weight_lb", "weapon", "armor")}
            if ref else {"key": g.key if g.key else None}
        )
        out.append(c.EquipmentItem(name=g.name, quantity=g.quantity, source=source, pack=pack, **fields))
    return out


async def get_equipment(session: AsyncSession, character_id: UUID) -> c.Equipment:
    row = await session.get(models.Character, character_id)
    if row is None:
        raise NotFound(str(character_id))
    ch = row.level_1_choices or {}
    options = (
        ("class", T.class_option(row.class_key, ch.get("class_equipment"))),
        ("background", T.background_option(row.background_key, ch.get("background_equipment"))),
    )
    grants = [(source, opt.items) for source, opt in options if opt]
    keys = {g.key for _, items in grants for g in items if g.key}
    keys |= {g.key for k in list(keys) for g in T.PACK_CONTENTS.get(k, ()) if g.key}
    ref_items = await _items(session, keys)
    gold = sum(opt.gold for _, opt in options if opt)
    items = [r for source, g in grants for r in _rows(g, source, None, ref_items)]
    return c.Equipment(gold=gold, items=items)
