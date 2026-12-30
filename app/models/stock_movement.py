from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship

from sqlalchemy import ForeignKey, Integer, DateTime, Date, func, Enum as SEnum
from datetime import datetime, date
from enum import StrEnum


class MovementType(StrEnum):
    IN = "IN"
    OUT = "OUT"

class StockMovement(db.Model):
    __tablename__ = "stock_movements"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    expiration_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    movement_type: Mapped[MovementType] = mapped_column(
        SEnum(MovementType, name="movement_type_enum", native_enum=True),
        nullable=False
    )
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    occurred_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    
    product: Mapped["Product"] = relationship(back_populates="stock_movement")
    user: Mapped["User"] = relationship(back_populates="stock_movement")