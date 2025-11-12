from nest.core import Controller, Get, Post, Patch, Delete, UseGuards
from src.services.google_service import GoogleService
from src.services.user_service import UserService
from typing import Annotated
from fastapi import Depends, status, HTTPException
from fastapi.responses import RedirectResponse
from src.dependencies.current_user import get_current_user
from src.guards.auth_guard import IsAuthenticated
from src.guards.organization_guard import IsOrganizationOwner

@Controller("services", tag="Services")
class ServicesController:
    def __init__(self, google_service: GoogleService, user_service: UserService):
        self.user_service = user_service
        self.google_service = google_service
    
    @Get("/{organization_id}/google", response_model=str)
    @UseGuards(IsAuthenticated, IsOrganizationOwner)
    async def get_auth_url(self, user_id: Annotated[dict, Depends(get_current_user)], organization_id: str):
        user = await self.user_service.find(id=user_id)
        print(user.email)
        return await self.google_service.get_authorization_url(user.email)
    