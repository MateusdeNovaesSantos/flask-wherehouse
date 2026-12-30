from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship

from datetime import datetime
from sqlalchemy import String, Boolean, DateTime, func, Integer, text


class Sector(db.Model):
    __tablename__ = "sectors"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    code_prefix: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False, server_default=text("true"))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    last_seq: Mapped[int] = mapped_column(Integer, server_default=text("0"), nullable=False)
    
    user: Mapped[list["User"]] = relationship(back_populates="sector")
    product: Mapped[list["Product"]] = relationship(back_populates="sector")