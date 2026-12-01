"""API tests: join_code is visible only to the campaign's DM."""


async def _user(client, name):
    r = await client.post("/users", json={"username": name})
    return {"X-User-Id": r.json()["data"]["id"]}


async def _campaign(client, dm):
    r = await client.post("/campaigns", json={"name": "Camp", "join_code": "SECRET"}, headers=dm)
    assert r.status_code == 201
    return r.json()["data"]


async def test_create_returns_code_to_dm(client):
    dm = await _user(client, "dm")
    c = await _campaign(client, dm)
    assert c["join_code"] == "SECRET"


async def test_list_and_get_show_code_to_dm_only(client):
    dm = await _user(client, "dm")
    other = await _user(client, "player")
    c = await _campaign(client, dm)

    r = await client.get("/campaigns", headers=dm)
    assert [x["join_code"] for x in r.json()["data"]] == ["SECRET"]
    r = await client.get(f"/campaigns/{c['id']}", headers=dm)
    assert r.json()["data"]["join_code"] == "SECRET"

    for headers in (other, {}, {"X-User-Id": "not-a-uuid"}):
        r = await client.get("/campaigns", headers=headers)
        assert [x["join_code"] for x in r.json()["data"]] == [None]
        r = await client.get(f"/campaigns/{c['id']}", headers=headers)
        assert r.status_code == 200
        assert r.json()["data"]["join_code"] is None


async def test_join_by_code_works_but_hides_code(client):
    dm = await _user(client, "dm")
    player = await _user(client, "player")
    c = await _campaign(client, dm)

    r = await client.post("/campaigns/join", json={"join_code": "SECRET"}, headers=player)
    assert r.status_code == 200
    data = r.json()["data"]
    assert data["id"] == c["id"]
    assert data["join_code"] is None

    r = await client.post("/campaigns/join", json={"join_code": "SECRET"}, headers=dm)
    assert r.json()["data"]["join_code"] == "SECRET"
