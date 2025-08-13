from contextlib import asynccontextmanager

import starlette.status as st
from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from app.clients.tron_client import fetch_tron_info
from app.db.session import engine
from app.db.session import get_db as db_dependency
from app.models import HybridBase, TronRequest, TronResponse
from app.repositories.requests_repository import RequestsRepository
from app.utils.errors import raise_http_error


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create the tables in the database
    async with engine.begin() as conn:
        await conn.run_sync(HybridBase.metadata.create_all)
    yield


api = FastAPI(lifespan=lifespan)


@api.post("/tron-info", response_model=TronResponse)
async def post_tron_info(
    request: TronRequest,
    db: AsyncSession = Depends(db_dependency),
) -> TronResponse:
    """
    POST /tron-info – fetch address data, persist it and return all fields.
    """
    try:
        data = await fetch_tron_info(request.address)
    except Exception as exc:
        raise_http_error(st.HTTP_400_BAD_REQUEST, str(exc))

    repo = RequestsRepository(db)
    try:
        new_row = await repo.create(
            address=request.address,
            bandwidth=data["bandwidth"],
            energy=data["energy"],
            balance=data["balance"],
        )
    except Exception as exc:
        raise_http_error(
            st.HTTP_500_INTERNAL_SERVER_ERROR, f"Database write failed: {exc}"
        )

    return TronResponse.model_validate(new_row)


@api.get("/requests", response_model=list[TronResponse])
async def get_requests(
    skip: int = 0,
    limit: int = 10,
    db: AsyncSession = Depends(db_dependency),
) -> list[TronResponse]:
    """
    GET /requests – paginated list of recent queries.
    """
    repo = RequestsRepository(db)
    try:
        rows = await repo.get_all(skip=skip, limit=limit)
    except Exception as exc:
        raise_http_error(
            st.HTTP_500_INTERNAL_SERVER_ERROR, f"Database read failed: {exc}"
        )

    return [TronResponse.model_validate(r) for r in rows]
