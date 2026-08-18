import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Body, Response

from src.services.user_management_service import UserManagementService
from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User
from src.schemas.user import RegUserData, ChangeUserRole
from src.dependencies.services import get_user_management_service
from src.utils.cookies import clear_tokens_cookies

router = APIRouter(
    prefix="/manager/users",
    tags=["manager_users"],
)


@router.post("/")
@require_permission("user", "write")
async def create_user(data: Annotated[RegUserData, Body()],
                      current_user: Annotated[User, Depends(get_current_user)],
                      service: Annotated[UserManagementService, Depends(get_user_management_service)]) -> dict:
    result = await service.create_user(data)
    logging.info(f"User: {current_user.id}, create user: {result['user_id']}")
    return {"message": "User created"}


@router.get("/{user_id}")
@require_permission("user", "read")
async def get_user(user_id: int, current_user: Annotated[User, Depends(get_current_user)],
                   service: Annotated[UserManagementService, Depends(get_user_management_service)]) -> dict:
    result = await service.get_user(user_id)
    logging.info(f"User: {current_user.id} get user: {user_id} data")
    return result


@router.get("/")
@require_permission("user", "read")
async def get_all_users(current_user: Annotated[User, Depends(get_current_user)],
                        service: Annotated[UserManagementService, Depends(get_user_management_service)]) -> dict:
    result = await service.get_users()
    logging.info(f"User: {current_user.id} get users list")
    return result


@router.put("/change_role")
@require_permission("user", "change_role")
async def change_user_role(data: Annotated[ChangeUserRole, Body()],
                           current_user: Annotated[User, Depends(get_current_user)],
                           service: Annotated[UserManagementService, Depends(get_user_management_service)]) -> dict:
    await service.change_user_role(data)
    logging.info(f"User: {current_user.id} change user:{data.id} role to {data.role_id}")
    return {"message": "Role changed"}


@router.put("/{user_id}")
@require_permission("user", "restore")
async def restore_user(user_id: int, current_user: Annotated[User, Depends(get_current_user)],
                       service: Annotated[UserManagementService, Depends(get_user_management_service)]) -> dict:
    await service.restore_user(user_id)
    logging.info(f"User: {current_user.id} restore user: {user_id}")
    return {"message": "User restored"}


@router.put("/")
@require_permission("user", "restore")
async def restore_all_users(current_user: Annotated[User, Depends(get_current_user)],
                            service: Annotated[UserManagementService, Depends(get_user_management_service)]) -> dict:
    await service.restore_all_users()
    logging.info(f"User: {current_user.id} restore all users")
    return {"message": "Users restored"}


@router.delete("/{user_id}")
@require_permission("user", "deactivate")
async def deactivate_user(user_id: int, current_user: Annotated[User, Depends(get_current_user)],
                          service: Annotated[UserManagementService, Depends(get_user_management_service)]) -> dict:
    await service.deactivate_user(user_id)
    logging.info(f"User: {current_user.id} deactivate user: {user_id}")
    return {"message": "User deactivated"}


@router.delete("/")
@require_permission("user", "deactivate")
async def deactivate_all_users(response: Response, current_user: Annotated[User, Depends(get_current_user)],
                               service: Annotated[UserManagementService, Depends(get_user_management_service)]) -> dict:
    await service.deactivate_all_users()
    logging.info(f"User: {current_user.id} deactivate all users")
    clear_tokens_cookies(response)
    return {"message": "Users deactivated"}
