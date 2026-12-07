"""Species spell table, the spells service and GET /characters/{id}/spells."""

import sys
import uuid
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent / "rules"))
from builders import build, build_level, make_ref  # noqa: E402

from app.db import models  # noqa: E402
from app.dnd_seed import parsers  # noqa: E402
from app.services import spells as svc  # noqa: E402
from app.services.character import NotFound  # noqa: E402
from app.services.rules import contracts as c  # noqa: E402
from app.services.rules.derive import (  # noqa: E402
    class_spell_keys, derive_sheet, magic_initiate_spell_keys, species_spell_keys,
)
from app.services.rules.tables import species as T  # noqa: E402

from tests.test_parsers import by_key, load  # noqa: E402

K = "srd-2024_"

EXPECTED = {
    ("Elf", "drow"): [("dancing-lights", 1), ("faerie-fire", 3), ("darkness", 5)],
    ("Elf", "high_elf"): [("prestidigitation", 1), ("detect-magic", 3), ("misty-step", 5)],
    ("Elf", "wood_elf"): [("druidcraft", 1), ("longstrider", 3), ("pass-without-trace", 5)],
    ("Gnome", "forest_gnome"): [("minor-illusion", 1), ("speak-with-animals", 1)],
    ("Gnome", "rock_gnome"): [("mending", 1), ("prestidigitation", 1)],
    ("Tiefling", "abyssal"): [("poison-spray", 1), ("ray-of-sickness", 3), ("hold-person", 5)],
    ("Tiefling", "chthonic"): [("chill-touch", 1), ("false-life", 3), ("ray-of-enfeeblement", 5)],
    ("Tiefling", "infernal"): [("fire-bolt", 1), ("hellish-rebuke", 3), ("darkness", 5)],
}


def test_species_spell_keys_are_pinned():
    got = {
        (species, key): list(opt.spell_keys)
        for species, (_, options) in T.SPECIES_OPTIONS.items() for key, opt in options.items() if opt.spell_keys
    }
    assert got == {k: [(K + s, lv) for s, lv in v] for k, v in EXPECTED.items()}


def test_each_key_name_appears_in_the_option_spells_or_text():
    for (species, key) in EXPECTED:
        opt = T.SPECIES_OPTIONS[species][1][key]
        for spell_key, _ in opt.spell_keys:
            name = spell_key.removeprefix(K).replace("-", " ").lower()
            assert name in (" ".join(opt.spells) + " " + opt.text).lower(), (key, spell_key)


def test_existing_spell_names_and_options_without_spells_are_unchanged():
    assert T.ELF_LINEAGE["drow"].spells == ("Dancing Lights",)
    assert T.GNOME_LINEAGE["rock_gnome"].spells == ("Mending", "Prestidigitation")
    assert all(not o.spell_keys for o in T.GOLIATH_ANCESTRY.values())
    assert all(not o.spell_keys for o in T.DRAGONBORN_ANCESTRY.values())


def test_species_spell_keys_respect_level():
    elf = build("fighter", species="elf")
    assert species_spell_keys("Elf", elf, 1) == [K + "prestidigitation"]
    assert species_spell_keys("Elf", elf, 3) == [K + "prestidigitation", K + "detect-magic"]
    assert species_spell_keys("Dwarf", elf, 9) == []


def test_class_spell_helper_matches_sheet():
    ref = make_ref()
    ch = build_level("wizard", 5, ref)
    cantrips, prepared, book = class_spell_keys(ch)
    sheet = derive_sheet(ch, ref)
    assert [ref.spells[k].name for k in cantrips] == sheet.cantrips
    assert [ref.spells[k].name for k in prepared] == sheet.prepared
    assert [ref.spells[k].name for k in book] == sheet.spellbook
    assert magic_initiate_spell_keys(ch) == []


def test_has_spells_on_the_sheet():
    ref = make_ref()
    assert derive_sheet(build("fighter"), ref).has_spells is False
    assert derive_sheet(build("wizard"), ref).has_spells is True
    assert derive_sheet(build("fighter", species="elf"), ref).has_spells is True  # species cantrip only
    assert derive_sheet(build("fighter", bg="acolyte"), ref).has_spells is True  # Magic Initiate only
    human = derive_sheet(build("fighter", species="human"), ref)
    assert human.has_spells is False  # Versatile Magic Initiate stores no choices: known gap


async def _save(session_factory, ch: c.CharacterChoices, extra_rows=()) -> uuid.UUID:
    ref = make_ref()
    async with session_factory() as s:
        for attr, table in (("species", models.RefSpecies), ("backgrounds", models.RefBackground),
                            ("feats", models.RefFeat), ("spells", models.RefSpell)):
            for obj in getattr(ref, attr).values():
                await s.merge(table(key=obj.key, name=obj.name, data=obj.model_dump(mode="json")))
        for obj in ref.classes.values():
            await s.merge(models.RefClass(key=obj.key, name=obj.name, data=obj.model_dump(mode="json"),
                                          subclass_of=obj.subclass_of))
        for a in ref.armor.values():
            await s.merge(models.RefItem(key=a.key, name=a.name, data=a.model_dump(mode="json")))
        for r in extra_rows:
            await s.merge(r)
        d = ch.model_dump(mode="json")
        row = models.Character(
            id=uuid.uuid4(), name=d["name"], class_key=d["class_key"], subclass_key=d["subclass_key"],
            background_key=d["background_key"], species_key=d["species_key"], species_choices=d["species_choices"],
            ability_method=d["ability_method"], base_scores=d["base_scores"], background_bonus=d["background_bonus"],
            level_1_choices=d["level_1_choices"], levels=d["levels"], details=d["details"], hp_lost=0,
        )
        s.add(row)
        await s.commit()
        return row.id


async def _page(session_factory, ch, extra_rows=()):
    cid = await _save(session_factory, ch, extra_rows)
    async with session_factory() as s:
        return await svc.get_spells(s, cid)


@pytest.mark.asyncio
async def test_wizard_spellbook_spell_not_prepared(session_factory):
    page = await _page(session_factory, build("wizard"))
    by_key_ = {s.key: s for s in page.spells}
    assert all(s.sources == ["class"] for s in page.spells)
    assert by_key_[K + "spell1"].prepared is True and by_key_[K + "spell4"].prepared is True
    assert by_key_[K + "spell5"].prepared is False and by_key_[K + "spell6"].prepared is False
    assert by_key_[K + "cantrip1"].prepared is True
    assert page.spellcasting == c.SpellSaveInfo(ability="int", save_dc=11, attack_bonus=3)
    assert page.slots == [2]
    assert [s.level for s in page.spells] == sorted(s.level for s in page.spells)  # cantrips first


@pytest.mark.asyncio
async def test_non_caster_with_species_cantrip(session_factory):
    page = await _page(session_factory, build("fighter", species="elf"))
    assert page.spellcasting is None and page.slots == []
    assert [(s.key, s.name, s.sources, s.prepared) for s in page.spells] == [
        (K + "prestidigitation", "Prestidigitation", ["species"], True)]
    assert page.spells[0].level is None and page.spells[0].desc is None


@pytest.mark.asyncio
async def test_spell_from_two_sources_is_one_entry(session_factory):
    page = await _page(session_factory, build("wizard", bg="acolyte"))
    entries = [s for s in page.spells if s.key == K + "cantrip1"]
    assert len(entries) == 1 and entries[0].sources == ["class", "magic_initiate"]
    # Magic Initiate's spell1 is also in the wizard's prepared list; spell5 only in the spellbook
    assert [s for s in page.spells if s.key == K + "spell1"][0].sources == ["class", "magic_initiate"]


@pytest.mark.asyncio
async def test_species_spell_locked_below_unlock_level(session_factory):
    ref = make_ref()
    low = await _page(session_factory, build("fighter", species="elf"))
    assert [s.key for s in low.spells] == [K + "prestidigitation"]
    high = await _page(session_factory, build_level("fighter", 3, ref, species="elf"))
    assert {s.key for s in high.spells} == {K + "prestidigitation", K + "detect-magic"}


@pytest.mark.asyncio
async def test_reference_fields_come_from_the_row_and_missing_rows_are_null(session_factory):
    detail = parsers.parse_spell(by_key(load("spells"), "srd-2024_fireball"))
    ch = build("fighter", species="elf").model_copy(deep=True)
    ch.level_1_choices.origin_feat_choices.cantrips = [detail.key]
    rows = [
        models.RefSpell(key=detail.key, name=detail.name, data=detail.model_dump(mode="json")),
    ]
    page = await _page(session_factory, ch, rows)
    fire = next(s for s in page.spells if s.key == detail.key)
    assert fire.name == "Fireball" and fire.level == 3 and fire.school == "Evocation"
    assert fire.desc and fire.casting_time and fire.range_text and fire.concentration is False
    assert fire.sources == ["magic_initiate"]

    missing = await _page(session_factory, build("fighter", species="elf"))
    assert missing.spells[0].name == "Prestidigitation" and missing.spells[0].desc is None
    assert missing.spells[0].level is None and missing.spells[0].casting_time is None


@pytest.mark.asyncio
async def test_missing_character(session_factory):
    async with session_factory() as s:
        with pytest.raises(NotFound):
            await svc.get_spells(s, uuid.uuid4())


@pytest.mark.asyncio
async def test_api_contract_and_access(client, session_factory):
    cid = await _save(session_factory, build("wizard"))
    r = await client.get(f"/characters/{cid}/spells")  # no auth header: readable like the character itself
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True and set(body["data"]) == {"spellcasting", "slots", "spells"}
    assert set(body["data"]["spellcasting"]) == {"ability", "save_dc", "attack_bonus"}
    assert set(body["data"]["spells"][0]) == set(c.SpellEntry.model_fields)
    sheet = (await client.get(f"/characters/{cid}")).json()["data"]["sheet"]
    assert sheet["has_spells"] is True
    assert body["data"]["slots"] == sheet["spell_slots"]
    assert (await client.get(f"/characters/{uuid.uuid4()}/spells")).status_code == 404
    assert (await client.get("/characters/not-a-uuid/spells")).status_code == 422
