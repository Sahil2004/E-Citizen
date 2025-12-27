from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime
from typing import Optional

class UserDTO(BaseModel):
    id: UUID
    name: Optional[str] = None
    email: EmailStr
    role: str
    updated_at: datetime
    created_at: datetime

class BasicUserDTO(BaseModel):
    id: UUID
    name: Optional[str] = None
    email: EmailStr
    updated_at: datetime
    created_at: datetime

class CreateUserDTO(BaseModel):
    name: str = None
    email: EmailStr
    password: str = None

class LoginUserDTO(BaseModel):
    email: EmailStr
    password: str
    device: str = None
    ip_address: str = None
    location: str = None