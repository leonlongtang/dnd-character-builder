"""Starting-equipment tables, the equipment service and GET /characters/{id}/equipment."""

import uuid

import pytest

from app.db import models
from app.dnd_seed import parsers
from app.services import equipment as svc
from app.services.character import NotFound
from app.services.rules.tables import equipment as T

from tests.test_parsers import by_key, load

pytestmark = pytest.mark.asyncio

K = "srd-2024_"
SRD_KEYS = {r["key"] for r in load("items")}

# Every option letter, with the gold it grants (item options: gold printed in the option text).
CLASS_OPTIONS = {
    "barbarian": {"A": 15, "B": 75}, "bard": {"A": 19, "B": 90}, "cleric": {"A": 7, "B": 110},
    "druid": {"A": 9, "B": 50}, "fighter": {"A": 4, "B": 11, "C": 155}, "monk": {"A": 11, "B": 50},
    "paladin": {"A": 9, "B": 150}, "ranger": {"A": 7, "B": 150}, "rogue": {"A": 8, "B": 100},
    "sorcerer": {"A": 28, "B": 50}, "warlock": {"A": 15, "B": 100}, "wizard": {"A": 5, "B": 55},
}
BACKGROUND_OPTIONS = {
    "acolyte": {"A": 8, "B": 50}, "criminal": {"A": 16, "B": 50}, "sage": {"A": 8, "B": 50},
    "soldier": {"A": 14, "B": 50},
}
GOLD_ONLY = {("barbarian", "B"), ("bard", "B"), ("cleric", "B"), ("druid", "B"), ("fighter", "C"), ("monk", "B"),
             ("paladin", "B"), ("ranger", "B"), ("rogue", "B"), ("sorcerer", "B"), ("warlock", "B"), ("wizard", "B"),
             *((b, "B") for b in BACKGROUND_OPTIONS)}


def test_every_class_option_has_an_entry_with_its_gold():
    for name, letters in CLASS_OPTIONS.items():
        for letter, gold in letters.items():
            opt = T.CLASS_EQUIPMENT[K + name][letter]
            assert opt.gold == gold, (name, letter)
            assert bool(opt.items) == ((name, letter) not in GOLD_ONLY), (name, letter)
    assert set(T.CLASS_EQUIPMENT) == {K + n for n in CLASS_OPTIONS}


def test_every_background_option_has_an_entry_with_its_gold():
    for name, letters in BACKGROUND_OPTIONS.items():
        for letter, gold in letters.items():
            opt = T.BACKGROUND_EQUIPMENT[K + name][letter]
            assert opt.gold == gold, (name, letter)
            assert bool(opt.items) == ((name, letter) not in GOLD_ONLY), (name, letter)
    assert set(T.BACKGROUND_EQUIPMENT) == {K + n for n in BACKGROUND_OPTIONS}


def test_table_covers_the_seeded_option_letters():
    for record, table in ((load("classes"), T.CLASS_EQUIPMENT), (load("backgrounds"), T.BACKGROUND_EQUIPMENT)):
        for r in record:
            if r.get("subclass_of"):
                continue
            assert r["key"] in table
    for r in load("classes"):
        if r.get("subclass_of"):
            continue
        parsed = parsers.parse_class(r)
        assert {o.letter for o in parsed.equipment_options} == set(T.CLASS_EQUIPMENT[parsed.key])


def test_every_item_key_exists_in_the_srd():
    grants = [g for table in (T.CLASS_EQUIPMENT, T.BACKGROUND_EQUIPMENT) for opts in table.values()
              for o in opts.values() for g in o.items]
    grants += [g for contents in T.PACK_CONTENTS.values() for g in contents]
    assert {g.key for g in grants if g.key} <= SRD_KEYS
    assert set(T.PACK_CONTENTS) <= SRD_KEYS and T.ARMOR_KEYS <= SRD_KEYS


def test_armor_keys_match_the_old_armor_table():
    assert T.armor_keys(K + "fighter", "A", K + "soldier", "A") == [K + "chain-mail"]
    assert T.armor_keys(K + "paladin", "A", K + "acolyte", "A") == [K + "chain-mail", K + "shield"]
    assert T.armor_keys(K + "fighter", "C", K + "soldier", "B") == []
    assert T.armor_keys(K + "wizard", "A", K + "sage", None) == []


# ------------------------------------------------------------------ service and API


async def _seed(session_factory, character):
    items = load("items")
    async with session_factory() as s:
        for k in SRD_KEYS:
            item = parsers.parse_item(by_key(items, k))
            s.add(models.RefItem(key=item.key, name=item.name, data=item.model_dump(mode="json")))
        s.add(character)
        await s.commit()


def _character(cls, bg, class_option, background_option):
    return models.Character(
        id=uuid.uuid4(), name="Test", class_key=K + cls, background_key=K + bg, species_key=K + "human",
        ability_method="standard_array", base_scores={}, background_bonus={},
        level_1_choices={"class_equipment": class_option, "background_equipment": background_option},
    )


async def _equipment(session_factory, character):
    await _seed(session_factory, character)
    async with session_factory() as s:
        return await svc.get_equipment(s, character.id)


async def test_martial_class_fighter_a(session_factory):
    eq = await _equipment(session_factory, _character("fighter", "soldier", "A", "B"))
    assert eq.gold == 4 + 50
    by_name = {(i.name, i.pack): i for i in eq.items}
    sword = by_name[("Greatsword", None)]
    assert (sword.quantity, sword.source, sword.key, sword.category) == (1, "class", K + "greatsword", "weapon")
    assert sword.weapon.damage_dice == "2d6" and sword.weapon.kind == "martial"
    assert by_name[("Chain Mail", None)].armor.ac_base == 16
    assert by_name[("Javelin", None)].quantity == 8
    assert not any(i.source == "background" for i in eq.items)


async def test_gold_only_option_grants_just_gold(session_factory):
    eq = await _equipment(session_factory, _character("fighter", "soldier", "C", "B"))
    assert eq.gold == 155 + 50 and eq.items == []


async def test_pack_is_split_into_contents(session_factory):
    eq = await _equipment(session_factory, _character("fighter", "soldier", "A", "B"))
    pack = [i for i in eq.items if i.pack == "Dungeoneer's Pack"]
    assert not any(i.name == "Dungeoneer's Pack" for i in eq.items)
    assert {(i.name, i.quantity) for i in pack} == {
        ("Backpack", 1), ("Caltrops", 1), ("Crowbar", 1), ("Oil", 2), ("Rations", 10), ("Rope", 1),
        ("Tinderbox", 1), ("Torch", 10), ("Waterskin", 1)}
    assert all(i.source == "class" and i.key and i.desc is not None for i in pack)


async def test_item_without_srd_entry_has_name_and_no_key(session_factory):
    eq = await _equipment(session_factory, _character("bard", "sage", "A", "B"))
    instrument = next(i for i in eq.items if i.name == "Musical Instrument of your choice")
    assert instrument.key is None and instrument.quantity == 1 and instrument.source == "class"
    assert instrument.desc is None and instrument.cost_gp is None and instrument.weapon is None


async def test_same_item_from_two_sources_stays_two_rows(session_factory):
    eq = await _equipment(session_factory, _character("rogue", "criminal", "A", "A"))
    daggers = [i for i in eq.items if i.key == K + "dagger"]
    assert sorted((i.source, i.quantity) for i in daggers) == [("background", 2), ("class", 2)]
    assert eq.gold == 8 + 16


async def test_missing_character(session_factory):
    async with session_factory() as s:
        with pytest.raises(NotFound):
            await svc.get_equipment(s, uuid.uuid4())


async def test_api_contract(client, session_factory):
    ch = _character("paladin", "acolyte", "A", "A")
    await _seed(session_factory, ch)
    r = await client.get(f"/characters/{ch.id}/equipment")
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True and set(body["data"]) == {"gold", "items"}
    assert body["data"]["gold"] == 9 + 8
    item = next(i for i in body["data"]["items"] if i["key"] == K + "chain-mail")
    assert set(item) == {"name", "quantity", "source", "pack", "key", "desc", "category", "cost_gp", "weight_lb",
                         "weapon", "armor"}
    assert item["armor"]["ac_base"] == 16 and item["pack"] is None
    pack = [i for i in body["data"]["items"] if i["pack"] == "Priest's Pack"]
    assert pack and all(i["source"] == "class" for i in pack)


async def test_api_unknown_character_is_404(client):
    r = await client.get(f"/characters/{uuid.uuid4()}/equipment")
    assert r.status_code == 404
    r = await client.get("/characters/not-a-uuid/equipment")
    assert r.status_code == 422
