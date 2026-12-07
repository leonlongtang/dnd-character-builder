"""API tests for /dnd/* against a test DB seeded from contract models."""
import pytest_asyncio

from app.db import models
from app.services import reference
from app.services.rules import contracts as c

WIZ, FIG, EVO = "srd-2024_wizard", "srd-2024_fighter", "srd-2024_evoker"
ADEPT = "toh_cantrip-adept"


def _ref(model, row_cls, obj, **extra):
    return row_cls(key=obj.key, name=obj.name, data=obj.model_dump(), **extra)


@pytest_asyncio.fixture(autouse=True)
async def seeded(session_factory):
    async with session_factory() as s:
        s.add_all(
            [
                _ref(c.RefSpecies, models.RefSpecies, c.RefSpecies(key="srd-2024_elf", name="Elf", speed=30)),
                _ref(c.RefSpecies, models.RefSpecies, c.RefSpecies(key="srd-2024_dwarf", name="Dwarf")),
                _ref(c.RefClass, models.RefClass, c.RefClass(key=WIZ, name="Wizard", hit_die=6), subclass_of=None),
                _ref(c.RefClass, models.RefClass, c.RefClass(key=FIG, name="Fighter", hit_die=10), subclass_of=None),
                _ref(c.RefClass, models.RefClass, c.RefClass(key=EVO, name="Evoker", subclass_of=WIZ), subclass_of=WIZ),
                # converted 2014 subclass: sorts before "Evoker" by name, but official comes first
                _ref(
                    c.RefClass, models.RefClass,
                    c.RefClass(key=ADEPT, name="Cantrip Adept", subclass_of=WIZ, source="Tome of Heroes"),
                    subclass_of=WIZ,
                ),
                _ref(
                    c.RefBackground,
                    models.RefBackground,
                    c.RefBackground(key="srd-2024_sage", name="Sage", abilities=["con", "int", "wis"]),
                ),
                _ref(c.RefFeat, models.RefFeat, c.RefFeat(key="srd-2024_alert", name="Alert", type="origin")),
                _ref(c.RefFeat, models.RefFeat, c.RefFeat(key="srd-2024_grappler", name="Grappler", type="general")),
                _ref(c.RefSpell, models.RefSpell, c.RefSpell(key="s_light", name="Light", level=0, class_keys=[WIZ])),
                _ref(c.RefSpell, models.RefSpell, c.RefSpell(key="s_fireball", name="Fireball", level=3, class_keys=[WIZ])),
                _ref(c.RefSpell, models.RefSpell, c.RefSpell(key="s_bless", name="Bless", level=1, class_keys=["srd-2024_cleric"])),
                models.RefClassSpells(class_key=WIZ, spell_keys=["s_light", "s_fireball"]),
                models.RefClassSpells(class_key="srd-2024_cleric", spell_keys=["s_bless"]),
                _ref(c.RefArmor, models.RefItem, c.RefArmor(key="i_chain", name="Chain Mail", ac_base=16)),
                _ref(c.RefArmor, models.RefItem, c.RefArmor(key="i_shield", name="Shield", ac_base=2, is_shield=True)),
            ]
        )
        await s.commit()


def _keys(r):
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True
    return [x["key"] for x in body["data"]]


async def test_species(client):
    assert _keys(await client.get("/dnd/species")) == ["srd-2024_dwarf", "srd-2024_elf"]
    r = await client.get("/dnd/species/srd-2024_elf")
    assert r.json()["data"]["speed"] == 30
    assert (await client.get("/dnd/species/nope")).status_code == 404


async def test_classes_nest_subclasses(client):
    r = await client.get("/dnd/classes")
    data = r.json()["data"]
    assert [x["key"] for x in data] == [FIG, WIZ]
    assert [s["key"] for s in data[1]["subclasses"]] == [EVO, ADEPT]
    assert data[0]["subclasses"] == []


async def test_class_detail(client):
    d = (await client.get(f"/dnd/classes/{WIZ}")).json()["data"]
    assert d["hit_die"] == 6 and [s["key"] for s in d["subclasses"]] == [EVO, ADEPT]
    sub = (await client.get(f"/dnd/classes/{EVO}")).json()["data"]
    assert sub["subclass_of"] == WIZ and "subclasses" not in sub
    assert (await client.get("/dnd/classes/nope")).status_code == 404


async def test_backgrounds(client):
    assert _keys(await client.get("/dnd/backgrounds")) == ["srd-2024_sage"]


async def test_feats_filter(client):
    assert len(_keys(await client.get("/dnd/feats"))) == 2
    assert _keys(await client.get("/dnd/feats?type=origin")) == ["srd-2024_alert"]
    assert (await client.get("/dnd/feats?type=bogus")).status_code == 422


async def test_spells_filter_class_and_level(client):
    assert len(_keys(await client.get("/dnd/spells"))) == 3
    assert _keys(await client.get(f"/dnd/spells?class_key={WIZ}")) == ["s_light", "s_fireball"]
    assert _keys(await client.get(f"/dnd/spells?class_key={WIZ}&max_level=2")) == ["s_light"]
    assert _keys(await client.get("/dnd/spells?max_level=1")) == ["s_light", "s_bless"]
    assert _keys(await client.get("/dnd/spells?class_key=srd-2024_unknown")) == []


async def test_items_category(client):
    assert len(_keys(await client.get("/dnd/items"))) == 2
    assert _keys(await client.get("/dnd/items?category=shield")) == ["i_shield"]
    assert _keys(await client.get("/dnd/items?category=armor")) == ["i_chain"]


async def test_options_missing_tables_return_empty(client, monkeypatch):
    monkeypatch.setattr(reference, "OPTION_TABLES", ("does_not_exist",))
    r = await client.get("/dnd/options")
    assert r.json() == {"success": True, "data": {}}


async def test_options_reads_tables_when_present(client, monkeypatch):
    # app.services.rules.contracts is a real module with no UPPER_CASE names -> empty dict, proving the read path.
    monkeypatch.setattr(reference, "OPTION_TABLES", ("contracts",))
    monkeypatch.setattr(reference.importlib, "import_module", lambda n: type("M", (), {"ALIGNMENTS": ["LG"], "_x": 1}))
    r = await client.get("/dnd/options")
    assert r.json()["data"] == {"contracts": {"ALIGNMENTS": ["LG"]}}


async def test_spell_details_full_text_sorted_and_skips_invalid(client, session_factory):
    async with session_factory() as s:
        for key, name, level in [("d_b", "Bless", 1), ("d_a", "Acid Arrow", 2), ("d_l", "Light", 0), ("d_a0", "Guidance", 1)]:
            d = c.RefSpellDetail(key=key, name=name, level=level, desc=f"{name} text", casting_time="action")
            s.add(_ref(c.RefSpellDetail, models.RefSpell, d))
        s.add(models.RefSpell(key="d_bad", name="Bad", data={"key": "d_bad", "name": "Bad", "level": "x"}))
        await s.commit()
    r = await client.get("/dnd/spells/details")
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True
    data = body["data"]
    assert "d_bad" not in [x["key"] for x in data]
    detail = [x for x in data if x["key"].startswith("d_")]
    assert [x["key"] for x in detail] == ["d_l", "d_b", "d_a0", "d_a"]
    assert all(x["desc"] == f"{x['name']} text" and x["casting_time"] == "action" for x in detail)
    keys = [(x["level"], x["name"]) for x in data]
    assert keys == sorted(keys)
