from nest.core import BaseGuard
from fastapi import Request
from jose import JWTError, jwt
from src.config.env import ACCESS_TOKEN_SECRET

class IsAuthenticated(BaseGuard):
    async def can_activate(self, request: Request, credentials=None) -> bool:
        access_token = request.cookies.get("access_token") or getattr(request.state, 'new_access_token', None)
        try:
            jwt.decode(access_token, ACCESS_TOKEN_SECRET, algorithms=["HS256"])
            return True
        except JWTError:
            return False