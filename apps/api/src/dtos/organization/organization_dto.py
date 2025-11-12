from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from src.dtos.user.user_dto import BasicUserDTO
from src.dtos.team.team_dto import BasicTeamDTO

class CreateOrganizationDTO(BaseModel):
    name: str
    description: str = None

class UpdateOrganizationDTO(BaseModel):
    name: str = None
    description: str = None

class OrganizationDTO(BaseModel):
    id: UUID
    name: str
    description: str = None
    owner_id: UUID
    created_at: datetime
    updated_at: datetime
    admins: list[BasicUserDTO] = []
    teams: list[BasicTeamDTO] = []