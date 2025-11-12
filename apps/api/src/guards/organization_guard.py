from nest.core import BaseGuard
from fastapi import Request, Response
from src.services.organization_service import OrganizationService
from src.dependencies.current_user import get_current_user
from fastapi import HTTPException, status

class IsOrganizationOwner(BaseGuard):
    async def can_activate(self, request: Request, response: Response) -> bool:
        user_id = await get_current_user(request)
        organization_id = request.path_params.get("organization_id")
        if not organization_id:
            return False
        organization_service = OrganizationService()
        organization = await organization_service.find(organization_id=organization_id)
        if not organization:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found.")
        if str(organization.owner_id) != str(user_id):
            return False
        return True

class IsOrganizationAdmin(BaseGuard):
    async def can_activate(self, request: Request, response: Response) -> bool:
        user_id = await get_current_user(request)
        organization_id = request.path_params.get("organization_id")
        if not organization_id:
            return False
        organization_service = OrganizationService()
        organization = await organization_service.find(organization_id=organization_id)
        if not organization:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found.")
        admin_ids = [str(admin.id) for admin in organization.admins]
        if str(organization.owner_id) != str(user_id) and str(user_id) not in admin_ids:
            return False
        return True