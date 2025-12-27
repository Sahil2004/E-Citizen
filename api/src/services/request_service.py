from nest.core.decorators.database import async_db_request_handler
from nest.core import Injectable
from src.config.config import config
from src.entities.requests_entity import RequestEntity
from src.entities.user_entity import UserEntity
from src.entities.comment_entity import CommentEntity
from fastapi import status, HTTPException
from sqlalchemy import select, update
from src.dtos.requests.organization_dto import CreateRequestDTO, UpdateRequestDTO
from sqlalchemy.orm import selectinload, load_only

@Injectable
class OrganizationService:
    def __init__(self):
        self.orm_config = config
        self.session = self.orm_config.get_session
    
    @async_db_request_handler
    async def create_organization(self, organization_data: CreateRequestDTO, owner_id: str) -> RequestEntity:
        new_organization = RequestEntity(**organization_data.dict(), owner_id=owner_id)
        try:
            async with self.session() as session:
                session.add(new_organization)
                await session.commit()
                return new_organization
        except Exception as e:
            await session.rollback()
            err_msg = str(e.orig).split(':')[-1].replace('\n', '').strip()
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
        pass
    
    # @async_db_request_handler
    # async def find(self, **kwargs) -> RequestEntity:
    #     organization_id = kwargs.get("organization_id")
    #     async with self.session() as session:
    #         try:
    #             result = select(OrganizationEntity).options(
    #                 selectinload(OrganizationEntity.admins),
    #                 selectinload(OrganizationEntity.teams).options(
    #                     selectinload(TeamEntity.members).load_only(UserEntity.id)
    #                 )
    #             ).where(OrganizationEntity.id == organization_id)
    #             return (await session.execute(result)).scalars().first()
    #         except:
    #             return None

    # @async_db_request_handler
    # async def findMany(self, **kwargs) -> list[OrganizationEntity]:
    #     organization_id = kwargs.get("organization_id")
    #     owner_id = kwargs.get("owner_id")
    #     async with self.session() as session:
    #         try:
    #             if organization_id:
    #                 result = select(OrganizationEntity).options(
    #                     selectinload(OrganizationEntity.admins),
    #                     selectinload(OrganizationEntity.teams).options(
    #                         selectinload(TeamEntity.members).load_only(UserEntity.id)
    #                     )
    #                 ).where(OrganizationEntity.id == organization_id)
    #             elif owner_id:
    #                 result = select(OrganizationEntity).options(
    #                     selectinload(OrganizationEntity.admins),
    #                     selectinload(OrganizationEntity.teams).options(
    #                         selectinload(TeamEntity.members).load_only(UserEntity.id)
    #                     )
    #                 ).where(OrganizationEntity.owner_id == owner_id)
    #             organizations = (await session.execute(result)).scalars().all()
    #             return organizations
    #         except:
    #             return None
        
    # @async_db_request_handler
    # async def findByIdAndDelete(self, organization_id: str, owner_id: str) -> bool:
    #     async with self.session() as session:
    #         try:
    #             result = select(OrganizationEntity).where(OrganizationEntity.id == organization_id, OrganizationEntity.owner_id == owner_id)
    #             organization = (await session.execute(result)).scalars().first()
    #             if organization:
    #                 await session.delete(organization)
    #                 await session.commit()
    #                 return True
    #             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found.")
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = str(e.orig).split(':')[-1].replace('\n', '').strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
    
    # @async_db_request_handler
    # async def findByIdAndUpdate(self, organization_id: str, org_data: UpdateRequestDTO) -> OrganizationEntity:
    #     async with self.session() as session:
    #         try:
    #             result = (
    #                 update(OrganizationEntity)
    #                 .where(OrganizationEntity.id == organization_id)
    #                 .values(**org_data.dict(exclude_unset=True))
    #                 .returning(OrganizationEntity)
    #             )
    #             updated_org = (await session.execute(result)).scalars().first()
    #             await session.commit()
    #             if updated_org:
    #                 await session.refresh(updated_org, attribute_names=["admins", "teams"])
    #                 for team in updated_org.teams:
    #                     await session.refresh(team, attribute_names=["members"])
    #             return updated_org
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = getattr(e, "orig", str(e))
    #             if hasattr(err_msg, "split"):
    #                 err_msg = str(err_msg).split(":")[-1].replace("\n", "").strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
    
    # @async_db_request_handler
    # async def add_admin(self, organization_id: str, user_id: str) -> OrganizationEntity:
    #     async with self.session() as session:
    #         try:
    #             org_res = select(OrganizationEntity).options(selectinload(OrganizationEntity.admins)).where(OrganizationEntity.id == organization_id)
    #             organization = (await session.execute(org_res)).scalars().first()
    #             if not organization:
    #                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found.")
    #             user_already_admin = any(str(admin.id) == user_id for admin in organization.admins)
    #             if user_already_admin:
    #                 raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is already an admin of this organization.")
    #             user_res = select(UserEntity).where(UserEntity.id == user_id)
    #             user = (await session.execute(user_res)).scalars().first()
    #             if not user:
    #                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    #             organization.admins.append(user)
    #             session.add(organization)
    #             await session.commit()
    #             await session.refresh(organization)
    #             return organization
    #         except HTTPException:
    #             await session.rollback()
    #             raise
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = getattr(e, "orig", str(e))
    #             if hasattr(err_msg, "split"):
    #                 err_msg = str(err_msg).split(":")[-1].replace("\n", "").strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
    
    # @async_db_request_handler
    # async def remove_admin(self, organization_id: str, user_id: str) -> OrganizationEntity:
    #     async with self.session() as session:
    #         try:
    #             org_res = select(OrganizationEntity).options(selectinload(OrganizationEntity.admins)).where(OrganizationEntity.id == organization_id)
    #             organization = (await session.execute(org_res)).scalars().first()
    #             if not organization:
    #                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found.")
    #             user_already_admin = any(str(admin.id) == user_id for admin in organization.admins)
    #             if not user_already_admin:
    #                 raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is not an admin of this organization.")
    #             user_res = select(UserEntity).where(UserEntity.id == user_id)
    #             user = (await session.execute(user_res)).scalars().first()
    #             if not user:
    #                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    #             organization.admins.remove(user)
    #             session.add(organization)
    #             await session.commit()
    #             await session.refresh(organization)
    #             return organization
    #         except HTTPException:
    #             await session.rollback()
    #             raise
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = getattr(e, "orig", str(e))
    #             if hasattr(err_msg, "split"):
    #                 err_msg = str(err_msg).split(":")[-1].replace("\n", "").strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)