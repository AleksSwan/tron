import pytest


@pytest.mark.asyncio
async def test_integration_post_and_get(async_client):
    address = "some_valid_address"
    resp = await async_client.post("/tron-info", json={"address": address})
    assert resp.status_code == 200

    data = resp.json()
    assert data["address"] == address


@pytest.mark.asyncio
async def test_get_requests(async_client):
    address = "some_valid_address_2"
    resp = await async_client.post("/tron-info", json={"address": address})
    resp = await async_client.post("/tron-info", json={"address": address})
    assert resp.status_code == 200

    resp = await async_client.get("/requests?skip=0&limit=50")
    records = resp.json()
    address_2_records = [records for record in records if record["address"] == address]
    assert len(address_2_records) == 2
