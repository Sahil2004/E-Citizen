from nest.core import Module
from src.services.user_service import UserService
from src.services.session_service import SessionService
from .user_controller import UserController

@Module(imports=[], controllers=[UserController], providers=[UserService, SessionService])
class UserModule:
    pass