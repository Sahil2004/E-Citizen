from nest.core.decorators.database import async_db_request_handler
from nest.core import Injectable
from src.config.config import config
from src.entities.session_entity import SessionEntity
from fastapi import status, HTTPException
from sqlalchemy import select

@Injectable
class SessionService:
    def __init__(self):
        self.orm_config = config
        self.session = self.orm_config.get_session
    
    @async_db_request_handler
    async def create_session(self, user_id: str, device: str = None, ip_address: str = None, location: str = None):
        new_session = SessionEntity(user_id=user_id, device=device, ip_address=ip_address, location=location)
        try:
            async with self.session() as session:
                session.add(new_session)
                await session.commit()
                return new_session
        except Exception as e:
            await session.rollback()
            err_msg = str(e.orig).split(':')[-1].replace('\n', '').strip()
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
        pass
    
    @async_db_request_handler
    async def find(self, **kwargs):
        session_id = kwargs.get("session_id")
        async with self.session() as session:
            try:
                result = select(SessionEntity).where(SessionEntity.id == session_id)
                session = (await session.execute(result)).scalars().first()
                return session
            except:
                return None
    
    @async_db_request_handler
    async def findByIdAndDelete(self, session_id: str, user_id: str):
        async with self.session() as session:
            try:
                result = select(SessionEntity).where(SessionEntity.id == session_id, SessionEntity.user_id == user_id)
                session_obj = (await session.execute(result)).scalars().first()
                if session_obj:
                    await session.delete(session_obj)
                    await session.commit()
                    return True
                return False
            except Exception as e:
                await session.rollback()
                err_msg = str(e.orig).split(':')[-1].replace('\n', '').strip()
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)