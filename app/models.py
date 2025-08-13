from datetime import datetime

from pydantic import BaseModel, ConfigDict
from sqlalchemy import DateTime, Float, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, MappedAsDataclass, mapped_column


class HybridBase(DeclarativeBase, MappedAsDataclass):
    """subclasses will be converted to dataclasses"""

    pass


class Request(HybridBase):
    __tablename__ = "requests"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True, autoincrement=True, init=False
    )
    address: Mapped[str] = mapped_column(String(64), nullable=False, unique=False)
    bandwidth: Mapped[float] = mapped_column(Float, nullable=False)
    energy: Mapped[float] = mapped_column(Float, nullable=False)
    balance: Mapped[float] = mapped_column(Float, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(
        DateTime, insert_default=datetime.utcnow
    )


class TronRequest(BaseModel):
    address: str


class TronResponse(BaseModel):
    id: int
    address: str
    timestamp: datetime
    bandwidth: float
    energy: float
    balance: float

    model_config = ConfigDict(from_attributes=True)
