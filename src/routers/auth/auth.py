import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Response, Request
from fastapi.params import Body

from src.dependencies.services import get_auth_service
from src.schemas.user import RegUserData, AuthData
from src.services.auth_service import AuthService
from src.utils.cookies import get_token_from_cookies, clear_tokens_cookies, set_cookie

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@router.post("/reg")
async def registration(data: Annotated[RegUserData, Body()],
                       response: Response, service: Annotated[AuthService, Depends(get_auth_service)]) -> dict:
    result = await service.register_user(data=data)
    set_cookie(response, result['access_token'], result['refresh_token'])
    logging.info(f"User: {result['user_id']} registered")
    return {"message": "User registered"}


@router.post("/login")
async def login(data: Annotated[AuthData, Body()], response: Response,
                service: Annotated[AuthService, Depends(get_auth_service)]) -> dict:
    clear_tokens_cookies(response)
    result = await service.login_user(data=data)
    set_cookie(response, result['access_token'], result['refresh_token'])
    logging.info(f"User: {result['user_id']} logged in")
    return {"message": "User logged in"}


@router.delete("/logout")
async def logout(request: Request, response: Response,
                 service: Annotated[AuthService, Depends(get_auth_service)]) -> dict:
    access_token = get_token_from_cookies(request)
    result = await service.logout_user(access_token)
    clear_tokens_cookies(response)
    logging.info(f"User: {result['user_id']} logged out")
    return {"message": "User logged out"}
