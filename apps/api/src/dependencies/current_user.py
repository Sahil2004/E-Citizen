from fastapi import Request
from jose import JWTError, jwt
from src.config.env import ACCESS_TOKEN_SECRET

async def get_current_user(request: Request):
    access_token = request.cookies.get("access_token") or getattr(request.state, 'new_access_token', None)
    if not access_token:
        return None
    try:
        user = jwt.decode(access_token, ACCESS_TOKEN_SECRET, algorithms=["HS256"])
        return user.get("user_id")
    except JWTError:
        return None
