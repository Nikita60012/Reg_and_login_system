from typing import Annotated
from fastapi import Depends, Request

from src.services.account_service import AccountService
from src.core.security import access_token_check
from src.exceptions.auth_errors import access_token_expire_error
from src.models import User
from src.dependencies.services import get_account_service
from src.utils.cookies import get_token_from_cookies


async def get_current_user(request: Request,
                           service: Annotated[AccountService, Depends(get_account_service)]) -> User:
    access_token = get_token_from_cookies(request)
    if not access_token:
        access_token_expire_error()
    user_id = access_token_check(access_token)
    user = await service.get_user_profile(user_id=user_id)
    return user
