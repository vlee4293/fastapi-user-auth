from fastapi import APIRouter, Depends

from src.auth.oauth2 import get_current_user
from src.users import schemas, models

user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.get("/me", response_model=schemas.UserResponse)
async def profile(user: models.User = Depends(get_current_user)):
    return user
