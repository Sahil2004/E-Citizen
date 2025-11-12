from __future__ import annotations
from src.config.config import config
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from datetime import datetime
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4
from .organization_admin_entity import organization_admins
from .team_member_entity import team_members

class UserEntity(config.Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(100), unique=False, nullable=True)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=True)
    salt: Mapped[str] = mapped_column(String(11), nullable=True)
    sessions: Mapped[list["SessionEntity"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    organizations_owned: Mapped[list["OrganizationEntity"]] = relationship(back_populates="owner", cascade="all, delete-orphan")
    organizations_admin: Mapped[list["OrganizationEntity"]] = relationship(secondary=organization_admins, back_populates="admins")
    teams_owned: Mapped[list["TeamEntity"]] = relationship(back_populates="owner", cascade="all, delete-orphan")
    teams: Mapped[list["TeamEntity"]] = relationship(secondary=team_members, back_populates="members")
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.current_timestamp())
