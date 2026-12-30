from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship

from sqlalchemy import String, Numeric, DateTime, func, ForeignKey, Integer, UniqueConstraint
from datetime import datetime, timezone
from decimal import Decimal


class Product(db.Model):
    __tablename__ = "products"
    
    __table_args__ = (
        UniqueConstraint("sector_id", "sector_seq", name="uq_product_sector_seq"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    sector_id: Mapped[int] = mapped_column(ForeignKey("sectors.id"), nullable=False)
    sector_seq: Mapped[int] = mapped_column(Integer, nullable=False)
    sku: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    product: Mapped[str] = mapped_column(String(150), nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None
    )
    
    inventory_balance: Mapped[list["InventoryBalance"]] = relationship(back_populates="product", cascade="all, delete-orphan")
    stock_movement: Mapped[list["StockMovement"]] = relationship(back_populates="product")
    sector: Mapped["Sector"] = relationship(back_populates="product")

    def soft_delete(self) -> None:
        self.deleted_at = datetime.now(timezone.utc)