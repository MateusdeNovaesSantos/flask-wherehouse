from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship

from sqlalchemy import ForeignKey, Integer, DateTime, Date, CheckConstraint, func, Index
from datetime import datetime, date

class InventoryBalance(db.Model):
    __tablename__ = "inventory_balances"
    
    __table_args__ = (
        CheckConstraint("quantity >= 0", name="ck_inventory_quantity_non_negative"),
            Index(
                "uq_product_expiration_nulls_not_distinct",
                "product_id",
                "expiration_date",
                unique=True,
                postgresql_nulls_not_distinct=True,
            ),
    )
    
    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False)
    expiration_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    
    product: Mapped["Product"] = relationship(back_populates="inventory_balance")