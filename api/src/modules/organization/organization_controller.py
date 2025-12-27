from nest.core import Controller, Get, Post, Patch, Delete, UseGuards
from src.services.request_service import OrganizationService
from src.services.user_service import UserService
from src.dtos.requests.organization_dto import CreateRequestDTO, RequestDTO, UpdateRequestDTO
from src.dtos.user.user_dto import CreateUserDTO
from typing import Annotated
from fastapi import Depends, status, HTTPException
from src.dependencies.current_user import get_current_user
from src.guards.auth_guard import IsAuthenticated
from src.guards.organization_guard import IsOrganizationOwner
import nanoid

@Controller("requests", tag="Requests")
class OrganizationController:
    def __init__(self, organization_service: OrganizationService, user_service: UserService):
        self.organization_service = organization_service
        self.user_service = user_service
    
    @Get("/", response_model=list[RequestDTO])
    @UseGuards(IsAuthenticated)
    async def get_requests(self, owner_id: Annotated[dict, Depends(get_current_user)]):
        return await self.organization_service.findMany(owner_id=owner_id) or []
    
    @Post("/", response_model=RequestDTO)
    @UseGuards(IsAuthenticated)
    async def create_request(self, org_data: CreateRequestDTO, owner_id: Annotated[dict, Depends(get_current_user)]):
        return await self.organization_service.create_organization(org_data, owner_id=owner_id)
    
    @Get("/{request_id}", response_model=RequestDTO)
    @UseGuards(IsAuthenticated)
    async def get_request(self, request_id: str):
        return await self.organization_service.find(organization_id=request_id)
    
    @Patch("/{request_id}", response_model=RequestDTO)
    @UseGuards(IsAuthenticated, IsOrganizationOwner)
    async def update_request(self, request_id: str, org_data: UpdateRequestDTO):
        return await self.organization_service.findByIdAndUpdate(request_id, org_data)
    
    @Delete("/{request_id}", response_model=bool)
    @UseGuards(IsAuthenticated, IsOrganizationOwner)
    async def delete_request(self, request_id: str, owner_id: Annotated[
        dict, Depends(get_current_user)
    ]):
        return await self.organization_service.findByIdAndDelete(request_id, owner_id)