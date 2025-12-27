from nest.core.decorators.database import async_db_request_handler
from nest.core import Injectable
from src.config.config import config
from src.entities.comment_entity import CommentEntity
from src.entities.requests_entity import RequestEntity
from src.entities.user_entity import UserEntity
from fastapi import status, HTTPException
from sqlalchemy import select, update, or_
from sqlalchemy.orm import selectinload
from src.dtos.comments.team_dto import CreateCommentDTO, UpdateCommentDTO

@Injectable
class TeamService:
    def __init__(self):
        self.orm_config = config
        self.session = self.orm_config.get_session
    
    @async_db_request_handler
    async def create_team(self, team_data: CreateCommentDTO, organization_id: str, owner_id: str) -> CommentEntity:
        new_team = CommentEntity(**team_data.dict(), organization_id=organization_id, owner_id=owner_id)
        try:
            async with self.session() as session:
                session.add(new_team)
                await session.commit()
                await session.refresh(new_team, attribute_names=["organization", "members", "owner"])
                result = select(CommentEntity).options(
                    selectinload(CommentEntity.members),
                    selectinload(CommentEntity.owner)
                ).where(CommentEntity.id == new_team.id)
                return (await session.execute(result)).scalars().first()
        except Exception as e:
            await session.rollback()
            err_msg = getattr(e, "orig", str(e))
            if hasattr(err_msg, "split"):
                err_msg = str(err_msg).split(":")[-1].replace("\n", "").strip()
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
    
    # @async_db_request_handler
    # async def find(self, **kwargs) -> TeamEntity:
    #     team_id = kwargs.get("team_id")
    #     async with self.session() as session:
    #         try:
    #             result = select(TeamEntity).options(
    #                 selectinload(TeamEntity.organization).selectinload(OrganizationEntity.admins),
    #                 selectinload(TeamEntity.members),
    #                 selectinload(TeamEntity.owner)
    #             ).where(TeamEntity.id == team_id)
    #             return (await session.execute(result)).scalars().first()
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = getattr(e, "orig", str(e))
    #             if hasattr(err_msg, "split"):
    #                 err_msg = str(err_msg).split(":")[-1].replace("\n", "").strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)

    # @async_db_request_handler
    # async def findMany(self, **kwargs) -> TeamEntity:
    #     organization_id = kwargs.get("organization_id")
    #     user_id = kwargs.get("user_id")
    #     async with self.session() as session:
    #         try:
    #             if organization_id:
    #                 result = select(TeamEntity).options(
    #                     selectinload(TeamEntity.organization).selectinload(OrganizationEntity.  admins),
    #                     selectinload(TeamEntity.members),
    #                     selectinload(TeamEntity.owner)
    #                 ).where(TeamEntity.organization_id == organization_id)
    #             elif user_id:
    #                 result = select(TeamEntity).options(
    #                     selectinload(TeamEntity.organization).selectinload(OrganizationEntity.admins),
    #                     selectinload(TeamEntity.members),
    #                     selectinload(TeamEntity.owner)
    #                 ).outerjoin(TeamEntity.members).where(or_(UserEntity.id == user_id, TeamEntity.owner_id == user_id)).distinct()
    #             return (await session.execute(result)).scalars().all()
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = getattr(e, "orig", str(e))
    #             if hasattr(err_msg, "split"):
    #                 err_msg = str(err_msg).split(":")[-1].replace("\n", "").strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
        
    # @async_db_request_handler
    # async def findByIdAndDelete(self, team_id: str) -> bool:
    #     async with self.session() as session:
    #         try:
    #             result = select(TeamEntity).where(TeamEntity.id == team_id)
    #             team = (await session.execute(result)).scalars().first()
    #             if team:
    #                 await session.delete(team)
    #                 await session.commit()
    #                 return True
    #             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found.")
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = str(e.orig).split(':')[-1].replace('\n', '').strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
    
    # @async_db_request_handler
    # async def findByIdAndUpdate(self, team_id: str, team_data: UpdateCommentDTO) -> TeamEntity:
    #     async with self.session() as session:
    #         try:
    #             result = update(TeamEntity).where(TeamEntity.id == team_id).values(**team_data.dict(exclude_unset=True)).returning(TeamEntity)
    #             updated_team = (await session.execute(result)).scalars().first()
    #             await session.commit()
    #             if updated_team:
    #                 await session.refresh(updated_team, attribute_names=["organization", "owner", "members"])
    #             return updated_team
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = getattr(e, "orig", str(e))
    #             if hasattr(err_msg, "split"):
    #                 err_msg = str(err_msg).split(":")[-1].replace("\n", "").strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)
    
    # @async_db_request_handler
    # async def add_member(self, team_id: str, user_id: str) -> OrganizationEntity:
    #     async with self.session() as session:
    #         try:
    #             team_res = select(TeamEntity).options(
    #                     selectinload(TeamEntity.organization).selectinload(OrganizationEntity.  admins),
    #                     selectinload(TeamEntity.members),
    #                     selectinload(TeamEntity.owner)
    #                 ).where(TeamEntity.id == team_id)
    #             team = (await session.execute(team_res)).scalars().first()
    #             if not team:
    #                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found.")
    #             user_already_member = any(str(member.id) == user_id for member in team.members)
    #             if user_already_member:
    #                 raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is already an member of this team.")
    #             user_res = select(UserEntity).where(UserEntity.id == user_id)
    #             user = (await session.execute(user_res)).scalars().first()
    #             if not user:
    #                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    #             team.members.append(user)
    #             session.add(team)
    #             await session.commit()
    #             await session.refresh(team)
    #             return team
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
    # async def remove_member(self, team_id: str, user_id: str) -> TeamEntity:
    #     async with self.session() as session:
    #         try:
    #             team_res = select(TeamEntity).options(
    #                 selectinload(TeamEntity.organization).selectinload(OrganizationEntity.admins),
    #                 selectinload(TeamEntity.members),
    #                 selectinload(TeamEntity.owner)
    #             ).where(TeamEntity.id == team_id)
    #             team = (await session.execute(team_res)).scalars().first()
    #             if not team:
    #                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found.")
    #             user_already_member = any(str(member.id) == user_id for member in team.members)
    #             if not user_already_member:
    #                 raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is not a member of this team.")
    #             user_res = select(UserEntity).where(UserEntity.id == user_id)
    #             user = (await session.execute(user_res)).scalars().first()
    #             if not user:
    #                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    #             team.members.remove(user)
    #             session.add(team)
    #             await session.commit()
    #             await session.refresh(team, attribute_names=["organization", "owner", "members"])
    #             return team
    #         except HTTPException:
    #             await session.rollback()
    #             raise
    #         except Exception as e:
    #             await session.rollback()
    #             err_msg = getattr(e, "orig", str(e))
    #             if hasattr(err_msg, "split"):
    #                 err_msg = str(err_msg).split(":")[-1].replace("\n", "").strip()
    #             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err_msg)