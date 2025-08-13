from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

# ──────── Engine / session factory ────────────────────────┐
DATABASE_URL = "sqlite+aiosqlite:///./app_tron.db"
engine: AsyncEngine = create_async_engine(
    DATABASE_URL,
    connect_args={"timeout": 30}
)
AsyncSessionLocal = async_sessionmaker(bind=engine, autoflush=False, autocommit=False)


async def get_db() -> AsyncSession:
    """
    Async generator that yields a session and closes it after the request.
    Used as a FastAPI dependency via ``Depends``.
    """
    async with AsyncSessionLocal() as db:
        try:
            yield db
        finally:
            await db.close()
