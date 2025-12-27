from __future__ import annotations
from src.config.config import config
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from datetime import datetime
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4

class UserEntity(config.Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(100), unique=False, nullable=True)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=True)
    salt: Mapped[str] = mapped_column(String(11), nullable=True)
    role: Mapped[str] = mapped_column(String(50), nullable=False, default="citizen")
    sessions: Mapped[list["SessionEntity"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    requests_created: Mapped[list["RequestEntity"]] = relationship(back_populates="owner", cascade="all, delete-orphan")
    comments_owned: Mapped[list["CommentEntity"]] = relationship(back_populates="owner", cascade="all, delete-orphan")
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.current_timestamp())
