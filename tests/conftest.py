import asyncio
import sys

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from app.db.session import get_db
from app.main import api
from app.models import Base

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

TEST_ENGINE = create_async_engine(
    "sqlite+aiosqlite:///:memory:?cache=shared",
    connect_args={"check_same_thread": False},
)

TestSessionLocal = sessionmaker(
    bind=TEST_ENGINE,
    class_=AsyncSession,
    expire_on_commit=False,
)


@pytest_asyncio.fixture(scope="session", autouse=True)
async def setup_database():
    async with TEST_ENGINE.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@pytest_asyncio.fixture
async def override_get_db():
    async with TestSessionLocal() as session:
        yield session


@pytest_asyncio.fixture(autouse=True)
def apply_db_override(override_get_db):
    api.dependency_overrides[get_db] = lambda: override_get_db


@pytest_asyncio.fixture
async def async_client():
    transport = ASGITransport(app=api)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client


# Patch the real Tron client with deterministic data.
@pytest.fixture(autouse=True)
def mock_fetch(monkeypatch) -> None:
    async def dummy(address: str) -> dict[str, float | int]:
        return {"bandwidth": 999.0, "energy": 50.0, "balance": 12345.6789}

    monkeypatch.setattr("app.main.fetch_tron_info", dummy)
