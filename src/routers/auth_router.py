import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Response, Request
from fastapi.params import Body

from dependencies.services import get_auth_service
from schemas.user import RegUserData, AuthData
from services.auth_service import AuthService
from utils.cookies import get_token_from_cookies, clear_tokens_cookies, set_cookie

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@router.post("/registration", tags=["registration"])
async def registration(user_data: Annotated[RegUserData, Body()],
                       response: Response, service: Annotated[AuthService, Depends(get_auth_service)]) -> dict:
    user_id, access_token, refresh_token = await service.register_user(user_data=user_data)
    set_cookie(response, access_token, refresh_token)
    logging.info(f"User: {user_id} registered")
    return {"message": "User registered"}


@router.post("/login", tags=["login"])
async def login(auth_data: Annotated[AuthData, Body()], response: Response,
                service: Annotated[AuthService, Depends(get_auth_service)]) -> dict:
    user_id, access_token, refresh_token = await service.login_user(auth_data=auth_data)
    set_cookie(response, access_token, refresh_token)
    logging.info(f"User: {user_id} logged in")
    return {"message": "User logged in"}


@router.post("/logout", tags=["logout"])
async def logout(request: Request, response: Response,
                 service: Annotated[AuthService, Depends(get_auth_service)]) -> dict:
    access_token = get_token_from_cookies(request)
    user_id = await service.logout_user(access_token)
    clear_tokens_cookies(response)
    logging.info(f"User: {user_id} logged out")
    return {"message": "User logged out"}
