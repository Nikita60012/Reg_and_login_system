import logging
from typing import Annotated
from fastapi import APIRouter, Request, Depends, Body

from schemas.user import RegUserData
from src.dependencies.services import get_admin_service
from src.schemas.admin import RegAdminData
from src.services.admin_service import AdminService
from src.utils.cookies import get_token_from_cookies

router = APIRouter(
    prefix="/admin",
    tags=["admin"],
)


@router.post("/create_admin", tags=["create_admin"])
async def create_admin(request: Request, admin_data: Annotated[RegAdminData, Body()],
                       session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.create_admin(admin_data, token)
    logging.info(f"Admin: {result['admin_id']} created an admin")
    return {"message": "Admin created"}


@router.put("/make_admin/{user_id}", tags=["make_admin"])
async def make_admin(user_id: int, request: Request,
                     session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.make_admin(token, user_id)
    logging.info(f"Admin: {result['admin_id']} made user: {user_id} is admin")
    return {"message": "Admin added"}


@router.put("/remove_admin/{user_id}", tags=["remove_admin"])
async def remove_admin(user_id: int, request: Request,
                       session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.remove_admin(token, user_id)
    logging.info(f"Admin: {result['admin_id']} removed admin rights from user: {user_id}")
    return {"message": "Admin removed"}


@router.post("/create_user", tags=["create_user"])
async def create_user(user_data: RegUserData, request: Request,
                      session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.create_user(token, user_data)
    logging.info(f"Admin: {result['admin_id']}, create user: {result['user_id']}")
    return {"message": "User created"}


@router.get("/get_user/{user_id}", tags=["get_user"])
async def get_user(user_id: int, request: Request,
                   session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.get_user(token, user_id)
    logging.info(f"Admin: {result['admin_id']} get user: {user_id} data")
    return {"user": result["use_data"]}


@router.get("/get_users", tags=["get_users"])
async def get_users(request: Request, session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.get_users(token)
    logging.info(f"Admin: {result['admin_id']} get users list")
    return {"users": result["users"]}


@router.delete("/delete_user/{user_id}", tags=["delete_user"])
async def deactivate_user(user_id: int, request: Request,
                          session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.deactivate_user(token, user_id)
    logging.info(f"Admin: {result['admin_id']} delete user: {user_id}")
    return {"message": "User deleted"}


@router.get("/tokens", tags=["get_tokens"])
async def get_tokens(request: Request, session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.get_tokens(token)
    logging.info(f"Admin: {result['admin_id']} get tokens list")
    return {"tokens": result["tokens"]}


@router.get("/token/{token_id}", tags=["get_token"])
async def get_token(token_id: int, request: Request,
                    session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.get_token(token, token_id)
    logging.info(f"Admin: {result['admin_id']} get token {token_id} data")
    return {"token": result["token"]}


@router.delete("/token_delete/{token_id}", tags=["token_delete"])
async def delete_token(token_id: int, request: Request,
                       session: Annotated[AdminService, Depends(get_admin_service)]) -> dict:
    token = get_token_from_cookies(request)
    result = await session.delete_token(token, token_id)
    logging.info(f"Admin: {result['admin_id']} delete token {token_id}")
    return {"message": "Token deleted"}


@router.post("/grant_access", tags=["grant_access"])
async def grant_access():
    # TODO
    return {"message": "Access granted"}


@router.post("/revoke_access", tags=["revoke_access"])
async def revoke_access():
    # TODO
    return {"message": "Access revoked"}
