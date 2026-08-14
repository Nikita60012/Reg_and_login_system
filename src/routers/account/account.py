import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Response, Request
from fastapi.params import Body

from src.dependencies.auth import get_current_user
from src.models import User
from src.dependencies.services import get_account_service
from src.services.account_service import AccountService
from src.utils.cookies import set_cookie, get_token_from_cookies, clear_tokens_cookies
from src.schemas.user import UserData, PassChange, AuthData

router = APIRouter(
    prefix="/user",
    tags=["user"],
)


@router.get("/")
async def get_user(current_user: Annotated[User, Depends(get_current_user)]) -> dict:
    logging.info(f"User: {current_user.id} got own info")
    return {"user": UserData.model_validate(current_user).model_dump()}


@router.put("/data")
async def update_user_data(data: Annotated[UserData, Body()],
                           current_user: Annotated[User, Depends(get_current_user)],
                           service: Annotated[AccountService, Depends(get_account_service)]) -> dict:
    await service.update_user_data(current_user.id, data)
    logging.info(f"User: {current_user.id} updated own info")
    return {"message": "User data updated"}


@router.put("/pass")
async def update_password(data: Annotated[PassChange, Body()],
                          current_user: Annotated[User, Depends(get_current_user)],
                          service: Annotated[AccountService, Depends(get_account_service)]) -> dict:
    await service.upd_user_pass(current_user, data)
    logging.info(f"User: {current_user.id} updated password")
    return {"message": "User password updated"}


@router.delete("/")
async def deactivate_user(response: Response,
                          current_user: Annotated[User, Depends(get_current_user)],
                          service: Annotated[AccountService, Depends(get_account_service)]) -> dict:
    await service.deactivate_user(current_user.id)
    clear_tokens_cookies(response)
    logging.info(f"User: {current_user.id} deactivated")
    return {"message": "User deactivated"}


@router.put("/restore")
async def restore_user(data: Annotated[AuthData, Body()], response: Response,
                       service: Annotated[AccountService, Depends(get_account_service())]) -> dict:
    result = await service.restore_user(data)
    clear_tokens_cookies(response)
    set_cookie(response, result["access_token"], result["refresh_token"])
    logging.info(f"User: {result['user_id']} restored")
    return {"message": "User restored"}


@router.post("/")
async def refresh_user(response: Response, request: Request,
                       service: Annotated[AccountService, Depends(get_account_service)]) -> dict:
    refresh_token = get_token_from_cookies(request, "refresh")
    result = await service.refresh_user_token(refresh_token)
    clear_tokens_cookies(response)
    set_cookie(response, result["access_token"], result["refresh_token"])
    logging.info(f"User: {result['user_id']} refreshed")
    return {"message": "User refreshed"}
