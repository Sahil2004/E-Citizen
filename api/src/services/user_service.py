from nest.core.decorators.database import async_db_request_handler
from nest.core import Injectable
from src.config.config import config
from src.entities.user_entity import UserEntity
from argon2 import PasswordHasher
from sqlalchemy import select
from fastapi import status, HTTPException
from nanoid import generate
from src.dtos.user.user_dto import CreateUserDTO

@Injectable
class UserService:
    def __init__(self):
        self.orm_config = config
        self.session = self.orm_config.get_session
        self.hasher = PasswordHasher()

    @async_db_request_handler
    async def create_user(self, user_data: CreateUserDTO):
        new_user = UserEntity(**user_data.dict())
        salt = generate(size=11)
        new_user.password = self.hasher.hash(new_user.password + salt)
        new_user.salt = salt
        try:
            async with self.session() as session:
                session.add(new_user)
                await session.commit()
                return new_user
        except Exception as e:
            await session.rollback()
            err_msg = str(e.orig).split(':')[-1].replace('\n', '').strip()
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
        pass

    @async_db_request_handler
    async def create_admin(self, user_data: CreateUserDTO):
        new_user = UserEntity(**user_data.dict())
        salt = generate(size=11)
        new_user.password = self.hasher.hash(new_user.password + salt)
        new_user.salt = salt
        new_user.role = "admin"
        try:
            async with self.session() as session:
                session.add(new_user)
                await session.commit()
                return new_user
        except Exception as e:
            await session.rollback()
            err_msg = str(e.orig).split(':')[-1].replace('\n', '').strip()
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
        pass

    def verify_password(self, hashed_password, plain_password):
        try:
            self.hasher.verify(hashed_password, plain_password)
            return True
        except:
            return False

    @async_db_request_handler
    async def find(self, **kwargs):
        email = kwargs.get("email")
        id = kwargs.get("id")
        async with self.session() as session:
            try:
                if id:
                    result = select(UserEntity).where(UserEntity.id == id)
                elif email:
                    result = select(UserEntity).where(UserEntity.email == email)
                user = (await session.execute(result)).scalars().first()
                return user
            except:
                return None