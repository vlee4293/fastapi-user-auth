from fastapi import APIRouter, Depends, HTTPException
from starlette import status

from src.auth.oauth2 import get_current_user, get_current_superuser
from src.users import schemas, models
from src.users.service import UserService, get_users_service

user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.get("/me", response_model=schemas.UserResponse)
async def profile(user: models.User = Depends(get_current_user)):
    return user


@user_router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    user: models.User = Depends(get_current_superuser),
    user_service: UserService = Depends(get_users_service),
):
    if user_id == user.id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    await user_service.delete_user(user_id)
