from nest.core import Controller, Get, Post, Patch, Delete, UseGuards
from src.services.comment_service import TeamService
from src.services.request_service import OrganizationService
from src.services.user_service import UserService
from src.dtos.comments.team_dto import CreateCommentDTO, CommentDTO, UpdateCommentDTO
from src.dtos.user.user_dto import CreateUserDTO
from typing import Annotated
from fastapi import Depends, status, HTTPException
from src.dependencies.current_user import get_current_user
from src.guards.auth_guard import IsAuthenticated
from src.guards.organization_guard import IsOrganizationAdmin
from src.guards.team_guard import IsTeamOwner
import nanoid

@Controller("comments", tag="Comments")
class TeamController:
    def __init__(self, team_service: TeamService, organization_service: OrganizationService, user_service: UserService):
        self.team_service = team_service
        self.organization_service = organization_service
        self.user_service = user_service
    
    @Get("/", response_model=list[CommentDTO])
    @UseGuards(IsAuthenticated)
    async def get_teams(self, user_id: Annotated[dict, Depends(get_current_user)]):
        return await self.team_service.findMany(user_id=user_id) or []

    @Post("/{request_id}", response_model=CommentDTO)
    @UseGuards(IsAuthenticated, IsOrganizationAdmin)
    async def create_comment(self, request_id: str, team_data: CreateCommentDTO, owner_id: Annotated[dict, Depends(get_current_user)]):
        return await self.team_service.create_team(team_data, organization_id=request_id, owner_id=owner_id)

    @Get("/{request_id}", response_model=list[CommentDTO])
    @UseGuards(IsAuthenticated)
    async def get_comments(self, request_id: str):
        return await self.team_service.findMany(organization_id=request_id) or []

    @Patch("/{comment_id}", response_model=CommentDTO)
    @UseGuards(IsAuthenticated, IsTeamOwner)
    async def update_comment(self, comment_id: str, team_data: UpdateCommentDTO):
        return await self.team_service.findByIdAndUpdate(comment_id, team_data)
    
    @Delete("/{comment_id}", response_model=bool)
    @UseGuards(IsAuthenticated, IsTeamOwner)
    async def delete_comment(self, comment_id: str):
        return await self.team_service.findByIdAndDelete(comment_id)
