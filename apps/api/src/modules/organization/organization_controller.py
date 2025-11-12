from nest.core import Controller, Get, Post, Patch, Delete, UseGuards
from src.services.organization_service import OrganizationService
from src.services.user_service import UserService
from src.services.email_service import EmailService
from src.dtos.organization.organization_dto import CreateOrganizationDTO, OrganizationDTO, UpdateOrganizationDTO
from src.dtos.user.user_dto import CreateUserDTO
from typing import Annotated
from fastapi import Depends, status, HTTPException
from src.dependencies.current_user import get_current_user
from src.guards.auth_guard import IsAuthenticated
from src.guards.organization_guard import IsOrganizationOwner
from src.config.emails.organization_invite import OrganizationInviteEmailConfig
import nanoid

@Controller("organizations", tag="Organizations")
class OrganizationController:
    def __init__(self, organization_service: OrganizationService, user_service: UserService, email_service: EmailService):
        self.organization_service = organization_service
        self.user_service = user_service
        self.email_service = email_service
    
    @Get("/", response_model=list[OrganizationDTO])
    @UseGuards(IsAuthenticated)
    async def get_organizations(self, owner_id: Annotated[dict, Depends(get_current_user)]):
        return await self.organization_service.findMany(owner_id=owner_id) or []
    
    @Post("/", response_model=OrganizationDTO)
    @UseGuards(IsAuthenticated)
    async def create_organization(self, org_data: CreateOrganizationDTO, owner_id: Annotated[dict, Depends(get_current_user)]):
        return await self.organization_service.create_organization(org_data, owner_id=owner_id)
    
    @Get("/{organization_id}", response_model=OrganizationDTO)
    @UseGuards(IsAuthenticated)
    async def get_organization(self, organization_id: str):
        return await self.organization_service.find(organization_id=organization_id)
    
    @Patch("/{organization_id}", response_model=OrganizationDTO)
    @UseGuards(IsAuthenticated, IsOrganizationOwner)
    async def update_organization(self, organization_id: str, org_data: UpdateOrganizationDTO):
        return await self.organization_service.findByIdAndUpdate(organization_id, org_data)
    
    @Delete("/{organization_id}", response_model=bool)
    @UseGuards(IsAuthenticated, IsOrganizationOwner)
    async def delete_organization(self, organization_id: str, owner_id: Annotated[
        dict, Depends(get_current_user)
    ]):
        return await self.organization_service.findByIdAndDelete(organization_id, owner_id)

    @Post("/{organization_id}/admin", response_model=OrganizationDTO)
    @UseGuards(IsAuthenticated, IsOrganizationOwner)
    async def invite_admin(self, organization_id: str, email: str):
        user = await self.user_service.find(email=email)
        random_password = None
        if not user:
            random_password = nanoid.generate(size=12)
            user_data = CreateUserDTO(email=email, password=random_password)
            user = await self.user_service.create_user(user_data)
        user_id = str(user.id)
        organization = await self.organization_service.find(organization_id=organization_id)
        if not organization:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found.")
        user_already_admin = any(str(admin.id) == user_id for admin in organization.admins)
        if user_already_admin:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is already an admin of this organization.")
        organization = await self.organization_service.add_admin(organization_id, user_id)
        email = OrganizationInviteEmailConfig(email, random_password, organization.name, "/login")
        await self.email_service.send_email(email.to_email, email.subject, email.body)
        return organization

    @Delete("/{organization_id}/admin/{user_id}", response_model=OrganizationDTO)
    @UseGuards(IsAuthenticated, IsOrganizationOwner)
    async def remove_admin(self, organization_id: str, user_id: str):
        organization = await self.organization_service.find(organization_id=organization_id)
        if not organization:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found.")
        user_already_admin = any(str(admin.id) == user_id for admin in organization.admins)
        if not user_already_admin:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is not an admin of this organization.")
        return await self.organization_service.remove_admin(organization_id, user_id)