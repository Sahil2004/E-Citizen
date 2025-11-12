from fastapi import Request
from jose import JWTError, jwt
from src.config.env import ACCESS_TOKEN_SECRET

async def get_current_session(request: Request):
    access_token = request.cookies.get("access_token")
    try:
        session = jwt.decode(access_token, ACCESS_TOKEN_SECRET, algorithms=["HS256"])
        return session.get("session_id")
    except JWTError:
        return None