from sqlalchemy import Table, Column, ForeignKey
from src.config.config import config

organization_admins = Table(
    "organization_admins",
    config.Base.metadata,
    Column("organization_id", ForeignKey("organizations.id"), primary_key=True),
    Column("user_id", ForeignKey("users.id"), primary_key=True),
)