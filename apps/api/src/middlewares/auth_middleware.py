from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
from jose import JWTError, jwt
from src.config.env import ACCESS_TOKEN_SECRET, REFRESH_TOKEN_SECRET
from src.services.session_service import SessionService
import datetime

class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        access_token = request.cookies.get("access_token")
        refresh_token = request.cookies.get("refresh_token")
        if (access_token == None) and (refresh_token == None):
            return await call_next(request)
        try:
            jwt.decode(access_token, ACCESS_TOKEN_SECRET, algorithms=["HS256"])
        except JWTError:
            try:
                _session = jwt.decode(refresh_token, REFRESH_TOKEN_SECRET, algorithms=["HS256"])
                session_id = _session.get("session_id")
                session_service = SessionService()
                session = await session_service.find(session_id=session_id)
                if session:
                    access_token_expires = int((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).timestamp())
                    access_token = jwt.encode({"user_id": str(session.user_id), "session_id": str(session.id), "exp": access_token_expires}, ACCESS_TOKEN_SECRET, algorithm="HS256")
                    request.state.new_access_token = access_token
            except JWTError:
                pass
        response = await call_next(request)
        response.set_cookie(key="access_token", value=request.state.new_access_token) if hasattr(request.state, 'new_access_token') else None
        return response