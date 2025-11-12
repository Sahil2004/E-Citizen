from nest.core import Controller, Get, Post, Patch, Delete, UseGuards
from src.services.team_service import TeamService
from src.services.organization_service import OrganizationService
from src.services.user_service import UserService
from src.services.email_service import EmailService
from src.dtos.team.team_dto import CreateTeamDTO, TeamDTO, UpdateTeamDTO
from src.dtos.user.user_dto import CreateUserDTO
from typing import Annotated
from fastapi import Depends, status, HTTPException
from src.dependencies.current_user import get_current_user
from src.guards.auth_guard import IsAuthenticated
from src.guards.organization_guard import IsOrganizationAdmin
from src.guards.team_guard import IsTeamOwner
from src.config.emails.team_invite import TeamInviteEmailConfig
import nanoid

@Controller("teams", tag="Teams")
class TeamController:
    def __init__(self, team_service: TeamService, organization_service: OrganizationService, user_service: UserService, email_service: EmailService):
        self.team_service = team_service
        self.organization_service = organization_service
        self.user_service = user_service
        self.email_service = email_service
    
    @Get("/", response_model=list[TeamDTO])
    @UseGuards(IsAuthenticated)
    async def get_teams(self, user_id: Annotated[dict, Depends(get_current_user)]):
        return await self.team_service.findMany(user_id=user_id) or []

    @Post("/{organization_id}", response_model=TeamDTO)
    @UseGuards(IsAuthenticated, IsOrganizationAdmin)
    async def create_team(self, organization_id: str, team_data: CreateTeamDTO, owner_id: Annotated[dict, Depends(get_current_user)]):
        return await self.team_service.create_team(team_data, organization_id=organization_id, owner_id=owner_id)

    @Get("/{organization_id}", response_model=list[TeamDTO])
    @UseGuards(IsAuthenticated)
    async def get_organization_teams(self, organization_id: str):
        return await self.team_service.findMany(organization_id=organization_id) or []

    @Patch("/{team_id}", response_model=TeamDTO)
    @UseGuards(IsAuthenticated, IsTeamOwner)
    async def update_team(self, team_id: str, team_data: UpdateTeamDTO):
        return await self.team_service.findByIdAndUpdate(team_id, team_data)
    
    @Delete("/{team_id}", response_model=bool)
    @UseGuards(IsAuthenticated, IsTeamOwner)
    async def delete_team(self, team_id: str):
        return await self.team_service.findByIdAndDelete(team_id)

    @Post("/{team_id}/members", response_model=TeamDTO)
    @UseGuards(IsAuthenticated, IsTeamOwner)
    async def add_member(self, team_id: str, email: str):
        user = await self.user_service.find(email=email)
        random_password = None
        if not user:
            random_password = nanoid.generate(size=12)
            user_data = CreateUserDTO(email=email, password=random_password)
            user = await self.user_service.create_user(user_data)
        user_id = str(user.id)
        team = await self.team_service.find(team_id=team_id)
        if not team:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found.")
        user_already_member = any(str(member.id) == user_id for member in team.members)
        if user_already_member:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is already a member of this team.")
        team = await self.team_service.add_member(team_id, user_id)
        email = TeamInviteEmailConfig(email, random_password, team.name, team.organization.name, "/login")
        await self.email_service.send_email(email.to_email, email.subject, email.body)
        return team

    @Delete("/{team_id}/admin/{user_id}", response_model=TeamDTO)
    @UseGuards(IsAuthenticated, IsTeamOwner)
    async def remove_member(self, team_id: str, user_id: str):
        team = await self.team_service.find(team_id=team_id)
        if not team:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found.")
        user_already_member = any(str(member.id) == user_id for member in team.members)
        if not user_already_member:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is not a member of this team.")
        return await self.team_service.remove_member(team_id, user_id)