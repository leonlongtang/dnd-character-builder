"""load_ref and list_items read only armor from ref_items, even when other item kinds are seeded."""

import pytest

from app.db import models
from app.dnd_seed import parsers
from app.services import character, reference
from app.services.rules import contracts as c

from tests.test_parsers import by_key, load

pytestmark = pytest.mark.asyncio


async def _seed_items(session_factory, keys, legacy=None):
    items = load("items")
    async with session_factory() as s:
        for k in keys:
            item = parsers.parse_item(by_key(items, k))
            s.add(models.RefItem(key=item.key, name=item.name, data=item.model_dump(mode="json")))
        if legacy:  # pre-reseed row: flat RefArmor
            s.add(models.RefItem(key=legacy.key, name=legacy.name, data=legacy.model_dump()))
        await s.commit()


KEYS = ["srd-2024_chain-mail", "srd-2024_shield", "srd-2024_greatsword", "srd-2024_dungeoneers-pack"]


async def test_load_ref_ignores_non_armor_rows(session_factory):
    await _seed_items(session_factory, KEYS)
    async with session_factory() as s:
        ref = await character.load_ref(s)
    assert set(ref.armor) == {"srd-2024_chain-mail", "srd-2024_shield"}
    assert ref.armor["srd-2024_chain-mail"] == c.RefArmor(
        key="srd-2024_chain-mail", name="Chain Mail", ac_base=16
    )
    assert ref.armor["srd-2024_shield"].is_shield


async def test_list_items_ignores_non_armor_rows(session_factory):
    await _seed_items(session_factory, KEYS)
    async with session_factory() as s:
        everything = await reference.list_items(s)
        shields = await reference.list_items(s, "shield")
        armor = await reference.list_items(s, "armor")
    assert [i["key"] for i in everything] == ["srd-2024_chain-mail", "srd-2024_shield"]
    assert set(everything[0]) == set(c.RefArmor.model_fields)
    assert [i["key"] for i in shields] == ["srd-2024_shield"]
    assert [i["key"] for i in armor] == ["srd-2024_chain-mail"]


async def test_legacy_flat_armor_rows_still_read(session_factory):
    legacy = c.RefArmor(key="old_plate", name="Old Plate", ac_base=18)
    await _seed_items(session_factory, ["srd-2024_greatsword"], legacy=legacy)
    async with session_factory() as s:
        ref = await character.load_ref(s)
        listed = await reference.list_items(s)
    assert set(ref.armor) == {"old_plate"} and [i["key"] for i in listed] == ["old_plate"]
