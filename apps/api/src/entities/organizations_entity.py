from __future__ import annotations
from src.config.config import config
from sqlalchemy import String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from datetime import datetime
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4
from .organization_admin_entity import organization_admins

class OrganizationEntity(config.Base):
    __tablename__ = "organizations"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(100), unique=False, nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    owner_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    owner: Mapped["UserEntity"] = relationship(back_populates="organizations_owned")
    admins: Mapped[list["UserEntity"]] = relationship(secondary=organization_admins, back_populates="organizations_admin")
    teams: Mapped[list["TeamEntity"]] = relationship(back_populates="organization", cascade="all, delete-orphan")
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.current_timestamp())
