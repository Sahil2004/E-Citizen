from nest.core import Controller, Get, Post, UseGuards
from src.services.user_service import UserService
from src.services.session_service import SessionService
from src.dtos.user.user_dto import CreateUserDTO, LoginUserDTO, UserDTO
from src.dtos.general.success_dto import SuccessResponse
from jose import jwt
from fastapi import status, Depends, Response, HTTPException
import datetime
from src.config.env import REFRESH_TOKEN_SECRET, ACCESS_TOKEN_SECRET
from typing import Annotated
from src.dependencies.current_user import get_current_user
from src.dependencies.current_session import get_current_session
from src.guards.auth_guard import IsAuthenticated

@Controller("users", tag="Users")
class UserController:
    def __init__(self, user_service: UserService, session_service: SessionService):
        self.user_service = user_service
        self.session_service = session_service

    @Post("/", response_model=UserDTO)
    async def create_user(self, user_data: CreateUserDTO):
        return await self.user_service.create_user(user_data)

    @Post("/admin", response_model=UserDTO)
    async def create_admin(self, user_data: CreateUserDTO):
        return await self.user_service.create_admin(user_data)

    @Get("/", response_model=UserDTO)
    async def get_currently_authenticated_user(self, user: Annotated[dict, Depends(get_current_user)]):
        if user == None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
        return await self.user_service.find(id=user)

    @Post("/login", response_model=UserDTO)
    async def login_user(self, user_data: LoginUserDTO, _user: Annotated[dict, Depends(get_current_user)], response: Response):
        if _user != None:
            if response.headers.get("set-cookie"):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="You are already logged in with some id. Please logout first to login again.",
                    headers={
                        "set-cookie": response.headers.get("set-cookie")
                    }
                )
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="You are already logged in with some id. Please logout first to login again."
                )
        user = await self.user_service.find(email=user_data.email)
        if (user == None) or (not self.user_service.verify_password(user.password, user_data.password + user.salt)):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid credentials")
        session = await self.session_service.create_session(user_id=user.id, device=user_data.device, ip_address=user_data.ip_address, location=user_data.location)
        access_token_expires = int((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).timestamp())
        access_token = jwt.encode({"user_id": str(user.id), "session_id": str(session.id), "exp": access_token_expires}, ACCESS_TOKEN_SECRET, algorithm="HS256")
        refresh_token_expires = int((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=365)).timestamp())
        refresh_token = jwt.encode({"session_id": str(session.id), "exp": refresh_token_expires}, REFRESH_TOKEN_SECRET, algorithm="HS256")
        response.set_cookie(key="access_token", value=access_token)
        response.set_cookie(key="refresh_token", value=refresh_token)
        return UserDTO.model_validate(user.__dict__)
    
    @Post("/logout", response_model=SuccessResponse)
    @UseGuards(IsAuthenticated)
    async def logout_user(self, response: Response, user: Annotated[dict, Depends(get_current_user)], session: Annotated[dict, Depends(get_current_session)]):
        try:
            await self.session_service.findByIdAndDelete(session_id=session, user_id=user)
            response.delete_cookie(key="access_token")
            response.delete_cookie(key="refresh_token")
            return SuccessResponse(message="Logged out successfully")
        except Exception as e:
            err_msg = str(e)
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
    