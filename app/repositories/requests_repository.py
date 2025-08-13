import logging
from dataclasses import asdict
from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Request as ORMRequest

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.DEBUG
)
logger = logging.getLogger(__name__)


class RequestsRepository:
    def __init__(self, db: AsyncSession):
        if db is None:
            raise ValueError("db cannot be None")
        self.db = db

    async def create(
        self,
        address: str,
        bandwidth: float,
        energy: float,
        balance: float,
    ) -> ORMRequest:
        """
        Create a new request.
        """
        logger.info(
            f"Creating new request: {address=} {bandwidth=} {energy=} {balance=}"
        )
        obj: ORMRequest = ORMRequest(
            address=address,
            bandwidth=bandwidth,
            energy=energy,
            balance=balance,
            timestamp=datetime.now(timezone.utc),
        )

        logger.debug(f"ORM: {obj}")
        logger.debug(f"Schema: {asdict(obj)}")
        logger.debug(f"DB: {self.db}")

        self.db.add(obj)
        await self.db.commit()
        await self.db.refresh(obj)
        logger.debug(f"in DB: {asdict(obj)}")

        logger.info(f"Created new request: {obj}")
        return obj

    async def get_all(
        self, skip: int = 0, limit: Optional[int] = None
    ) -> List[ORMRequest]:
        """
        Get all requests.
        """
        stmt = select(ORMRequest).order_by(ORMRequest.timestamp.desc())
        if skip:
            stmt = stmt.offset(skip)
        if limit is not None:
            stmt = stmt.limit(limit)
        result = await self.db.execute(stmt)
        return result.scalars().all()
