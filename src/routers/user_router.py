import logging
from dataclasses import asdict
from typing import Annotated
from fastapi import APIRouter, Depends, Response, Request
from fastapi.params import Body

from src.dependencies.services import get_user_service
from src.services.user_service import UserService
from src.utils.cookies import set_cookie, get_token_from_cookies, clear_tokens_cookies
from src.schemas.user import UserData, PassChange

router = APIRouter(
    prefix="/user",
    tags=["user"],
)


@router.get("/", tags=["user_get"])
async def get_user(request: Request, session: Annotated[UserService, Depends(get_user_service)]) -> dict:
    token = get_token_from_cookies(request)
    user = await session.get_user(token)
    logging.info(f"User info received")
    return asdict(user)


@router.put("/update_user_data", tags=["update_user_data"])
async def update_user_data(request: Request, user_data: Annotated[UserData, Body()],
                           session: Annotated[UserService, Depends(get_user_service)]) -> dict:
    token = get_token_from_cookies(request)
    await session.update_user_data(token, user_data)
    logging.info(f"User info updated")
    return {"message": "User data updated"}


@router.put("/update_password", tags=["update_password"])
async def update_password(request: Request, data: Annotated[PassChange, Body()],
                          session: Annotated[UserService, Depends(get_user_service)]) -> dict:
    token = get_token_from_cookies(request)
    await session.upd_user_pass(token, data)
    logging.info(f"User password updated")
    return {"message": "User password updated"}


@router.delete("/delete_user", tags=["delete_user"])
async def deactivate_user(request: Request, response: Response,
                          session: Annotated[UserService, Depends(get_user_service)]) -> dict:
    token = get_token_from_cookies(request)
    user_id = await session.deactivate_user(token)
    clear_tokens_cookies(response)
    logging.info(f"User: {user_id} deleted")
    return {"message": "User deleted"}


@router.post("/refresh", tags=["refresh"])
async def refresh_user(request: Request, response: Response,
                       session: Annotated[UserService, Depends(get_user_service)]) -> dict:
    token = get_token_from_cookies(request, "refresh")
    user_id, access_token, refresh_token = await session.refresh_user_token(token)
    clear_tokens_cookies(response)
    set_cookie(response, access_token, refresh_token)
    logging.info(f"User: {user_id} refreshed")
    return {"message": "User refreshed"}
