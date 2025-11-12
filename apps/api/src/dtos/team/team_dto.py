from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from src.dtos.user.user_dto import BasicUserDTO
from typing import Optional

class CreateTeamDTO(BaseModel):
    name: str
    description: Optional[str] = None

class UpdateTeamDTO(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class TeamDTO(BaseModel):
    id: UUID
    name: str
    description: str = None
    owner: BasicUserDTO
    organization_id: UUID
    members: list[BasicUserDTO] = []
    created_at: datetime
    updated_at: datetime

class BasicTeamDTO(BaseModel):
    id: UUID
    name: str
    description: str = None
    owner_id: UUID
    organization_id: UUID
    members: list[UUID] = []
    created_at: datetime
    updated_at: datetime