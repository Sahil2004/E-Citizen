from nest.core import BaseGuard
from fastapi import Request, Response
from src.services.comment_service import TeamService
from src.dependencies.current_user import get_current_user
from fastapi import HTTPException, status

class IsTeamOwner(BaseGuard):
    async def can_activate(self, request: Request, response: Response) -> bool:
        user_id = await get_current_user(request)
        team_id = request.path_params.get("team_id")
        if not team_id:
            return False
        team_service = TeamService()
        team = await team_service.find(team_id=team_id)
        if not team:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found.")
        if (str(team.owner_id) != str(user_id)) and (str(team.organization.owner_id) != str(user_id)):
            return False
        return True