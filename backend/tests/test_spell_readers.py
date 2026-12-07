"""load_ref and list_spells accept slim and detail ref_spells rows and return the slim shape."""

import pytest

from app.db import models
from app.dnd_seed import parsers
from app.services import character, reference
from app.services.rules import contracts as c

from tests.test_parsers import by_key, load

pytestmark = pytest.mark.asyncio


async def _seed(session_factory):
    detail = parsers.parse_spell(by_key(load("spells"), "srd-2024_fireball"))
    slim = c.RefSpell(key="old_light", name="Light", level=0, school="Evocation")
    async with session_factory() as s:
        s.add(models.RefSpell(key=detail.key, name=detail.name, data=detail.model_dump(mode="json")))
        s.add(models.RefSpell(key=slim.key, name=slim.name, data=slim.model_dump(mode="json")))
        await s.commit()


async def test_load_ref_returns_slim_spells(session_factory):
    await _seed(session_factory)
    async with session_factory() as s:
        ref = await character.load_ref(s)
    assert set(ref.spells) == {"srd-2024_fireball", "old_light"}
    for spell in ref.spells.values():
        assert type(spell) is c.RefSpell


async def test_list_spells_returns_slim_shape(session_factory):
    await _seed(session_factory)
    async with session_factory() as s:
        spells = await reference.list_spells(s)
    assert [x["key"] for x in spells] == ["old_light", "srd-2024_fireball"]
    assert all(set(x) == set(c.RefSpell.model_fields) for x in spells)
