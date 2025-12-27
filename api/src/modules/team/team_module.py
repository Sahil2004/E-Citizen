from nest.core import Module
from .team_controller import TeamController
from src.services.comment_service import TeamService
from src.services.request_service import OrganizationService
from src.services.user_service import UserService

@Module(imports=[], controllers=[TeamController], providers=[TeamService, OrganizationService, UserService])
class TeamModule:
    pass