from unittest.mock import AsyncMock, patch

import pytest

from app.models import Request as ORMRequest
from app.repositories.requests_repository import RequestsRepository


@pytest.mark.asyncio
async def test_create_request(override_get_db):
    async with override_get_db as db:
        repo = RequestsRepository(db)
        address = "some_valid_address_create"
        bandwidth = 999.0
        energy = 50.0
        balance = 12345.6789

        request = await repo.create(
            address=address, bandwidth=bandwidth, energy=energy, balance=balance
        )
        assert isinstance(request, ORMRequest)
        assert request.address == address
        assert request.bandwidth == bandwidth
        assert request.energy == energy
        assert request.balance == balance


@pytest.mark.asyncio
async def test_create_request_duplicate_address(override_get_db):
    async with override_get_db as db:
        repo = RequestsRepository(db)
        address = "some_valid_address_duplicate"
        bandwidth = 999.0
        energy = 50.0
        balance = 12345.6789

        request1 = await repo.create(
            address=address, bandwidth=bandwidth, energy=energy, balance=balance
        )
        request2 = await repo.create(
            address=address, bandwidth=bandwidth, energy=energy, balance=balance
        )

        assert isinstance(request1, ORMRequest)
        assert isinstance(request2, ORMRequest)
        assert request1.address == address
        assert request2.address == address
        assert request1.bandwidth == bandwidth
        assert request2.bandwidth == bandwidth
        assert request1.energy == energy
        assert request2.energy == energy
        assert request1.balance == balance
        assert request2.balance == balance


@pytest.mark.asyncio
@patch("app.main.RequestsRepository")
async def test_get_requests_db_error(mock_repo, async_client):
    mock_repo.return_value.get_all = AsyncMock(
        side_effect=Exception("Database read failed")
    )
    response = await async_client.get("/requests")
    assert response.status_code == 500
    assert response.json()["detail"] == "Database read failed: Database read failed"
