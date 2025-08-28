from datetime import datetime, timedelta, timezone
from typing import Annotated, Dict, Any, Optional

import jwt
from jwt.exceptions import InvalidTokenError
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from starlette import status

from src.core.settings import settings
from src.auth.schemas import TokenPayload
from src.users.models import User
from src.users.service import get_users_service, UserService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def create_access_token(
    data: Dict[str, Any], expires_delta: Optional[timedelta] = None
):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(settings.JWT_EXP)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, settings.JWT_ALG)
    return encoded_jwt


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    user_service: UserService = Depends(get_users_service),
):
    credentials_exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, [settings.JWT_ALG])
        username = payload.get("sub")
        if username is None:
            raise credentials_exc
        token_data = TokenPayload(username=username)
    except InvalidTokenError:
        raise credentials_exc

    user = await user_service.get_user_by_name(token_data.username)
    if user is None:
        raise credentials_exc

    return user


async def get_current_superuser(user: User = Depends(get_current_user)):
    if not user.is_superuser:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    return user
