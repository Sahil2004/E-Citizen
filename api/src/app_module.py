from nest.core import PyNestFactory, Module
from fastapi.middleware.cors import CORSMiddleware
        
from .app_controller import AppController
from .app_service import AppService
from .config.config import config
from .modules.user.user_module import UserModule
from .modules.organization.organization_module import OrganizationModule
from .modules.team.team_module import TeamModule
from .middlewares.auth_middleware import AuthMiddleware

@Module(imports=[
    UserModule,
    OrganizationModule,
    TeamModule,
], controllers=[AppController], providers=[AppService])
class AppModule:
    pass


app = PyNestFactory.create(
    AppModule,
    description="This is ECitizen's API documentation.",
    title="ECitizen API Documentation",
    version="1.0.0",
    debug=True,
)

app.use(AuthMiddleware)

http_server = app.get_server()

_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
http_server.add_middleware(
    CORSMiddleware,
    allow_origins=_origins,        # or ["*"] for temporary debugging only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# @http_server.on_event("startup")
# async def startup_event():
    # await config.drop_all()
    # await config.create_all()
