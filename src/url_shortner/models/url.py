from sqlalchemy import String, Integer, DateTime,ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime


from url_shortner.extensions import Base
from fastapi import APIRouter, Depends
from url_shortner.utils.dependencies import get_current_user


class URL(Base):

    __tablename__ = "urls"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    original_url: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    short_code: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    click_count: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    owner_id: Mapped[int] = mapped_column(
    ForeignKey("users.id"),
    nullable=False
    )

    owner = relationship("User")