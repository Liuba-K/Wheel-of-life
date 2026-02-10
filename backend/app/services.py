from app.routes.structures import UserRepository
from app.models import User


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository: UserRepository = user_repository

    async def create_user(self, user: UserCreate):
        user_dict = user.model_dump()
        user_id = await self.user_repository.add(user_dict)
        return user_id