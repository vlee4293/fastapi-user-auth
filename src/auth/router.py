from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from starlette import status

from src.users import schemas
from src.users.service import UserService, get_users_service
from src.auth.utils import verify_password
from src.auth.oauth2 import create_access_token
from src.auth.schemas import Token

auth_router = APIRouter(prefix="/auth", tags=["auth"])


@auth_router.post("/login")
async def login(
    request: OAuth2PasswordRequestForm = Depends(),
    users_service: UserService = Depends(get_users_service),
):
    user = await users_service.get_user_by_name(request.username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Incorrect username or password",
        )

    if not verify_password(user.hashed_password, request.password):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Incorrect username or password",
        )

    access_token = create_access_token(data={"sub": user.username})
    return Token(access_token=access_token, token_type="bearer")


@auth_router.post("/register", response_model=schemas.UserResponse)
async def register(
    request: schemas.User, users_service: UserService = Depends(get_users_service)
):
    user = await users_service.create_user(request.username, request.password)
    return user
