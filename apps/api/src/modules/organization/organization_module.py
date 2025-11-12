from nest.core import Module
from .organization_controller import OrganizationController
from src.services.organization_service import OrganizationService
from src.services.user_service import UserService
from src.services.email_service import EmailService

@Module(imports=[], controllers=[OrganizationController], providers=[OrganizationService, UserService, EmailService])
class OrganizationModule:
    pass