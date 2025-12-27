from nest.core import Module
from .organization_controller import OrganizationController
from src.services.request_service import OrganizationService
from src.services.user_service import UserService

@Module(imports=[], controllers=[OrganizationController], providers=[OrganizationService, UserService])
class OrganizationModule:
    pass