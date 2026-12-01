async def test_docs_ok(client):
    r = await client.get("/docs")
    assert r.status_code == 200


async def test_health(client):
    r = await client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
