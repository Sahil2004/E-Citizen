from sqlalchemy import Table, Column, ForeignKey
from src.config.config import config

team_members = Table(
    "team_members",
    config.Base.metadata,
    Column("team_id", ForeignKey("teams.id"), primary_key=True),
    Column("user_id", ForeignKey("users.id"), primary_key=True),
)