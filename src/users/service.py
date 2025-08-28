from fastapi import Depends

from src.auth.utils import get_password_hash
from src.users.models import User
from src.users.repository import UserRepository, get_user_repository


class UserService:
    def __init__(self, repo: UserRepository) -> None:
        self.repo = repo

    async def create_user(self, username: str, password: str) -> User:
        hashed_password = get_password_hash(password)
        user = await self.repo.create_user(username, hashed_password)
        await self.repo.db.commit()
        return user

    async def get_user_by_name(self, username: str) -> User | None:
        return await self.repo.get_user_by_name(username)

    async def delete_user(self, id: int):
        await self.repo.delete_user(id)
        await self.repo.db.commit()


def get_users_service(repo: UserRepository = Depends(get_user_repository)):
    return UserService(repo)
