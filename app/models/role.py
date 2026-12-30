from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship

from sqlalchemy import Boolean, String, Text


class Role(db.Model):
    __tablename__ = "roles"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text(), nullable=True)
    can_access_all_sectors: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    user: Mapped[list["User"]] = relationship(back_populates="role")