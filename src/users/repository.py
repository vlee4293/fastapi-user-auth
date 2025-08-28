from fastapi import Depends
from sqlalchemy import select, delete
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from src.users.models import User
from src.core.database import get_db


class UserRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def create_user(self, username: str, hashed_password: str) -> User:
        try:
            user = User(username=username, hashed_password=hashed_password)
            self.db.add(user)
            await self.db.flush()
            return user
        except IntegrityError:
            await self.db.rollback()
            raise

    async def get_user_by_name(self, username: str) -> User | None:
        stmt = select(User).where(User.username == username)
        result = await self.db.execute(stmt)
        user = result.scalar_one_or_none()
        if user:
            return user

    async def delete_user(self, id: int):
        stmt = delete(User).where(User.id == id)
        await self.db.execute(stmt)


def get_user_repository(db: AsyncSession = Depends(get_db)):
    return UserRepository(db)
