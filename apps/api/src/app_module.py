from nest.core import PyNestFactory, Module
        
from .app_controller import AppController
from .app_service import AppService
from .config.config import config
from .modules.user.user_module import UserModule
from .modules.organization.organization_module import OrganizationModule
from .modules.team.team_module import TeamModule
from .modules.services.services_module import ServicesModule
from .middlewares.auth_middleware import AuthMiddleware

@Module(imports=[
    UserModule,
    OrganizationModule,
    TeamModule,
    ServicesModule
], controllers=[AppController], providers=[AppService])
class AppModule:
    pass


app = PyNestFactory.create(
    AppModule,
    description="This is HeyElix's API documentation.",
    title="HeyElix API Documentation",
    version="1.0.0",
    debug=True,
)

app.use(AuthMiddleware)

http_server = app.get_server()

# @http_server.on_event("startup")
# async def startup_event():
    # await config.drop_all()
    # await config.create_all()
                