from nest.core import Module
from .team_controller import TeamController
from src.services.team_service import TeamService
from src.services.organization_service import OrganizationService
from src.services.user_service import UserService
from src.services.email_service import EmailService

@Module(imports=[], controllers=[TeamController], providers=[TeamService, OrganizationService, UserService, EmailService])
class TeamModule:
    pass