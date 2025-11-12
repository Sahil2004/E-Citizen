from nest.core import Module
from .services_controller import ServicesController
from src.services.google_service import GoogleService
from src.services.user_service import UserService

@Module(imports=[], controllers=[ServicesController], providers=[GoogleService, UserService])
class ServicesModule:
    pass