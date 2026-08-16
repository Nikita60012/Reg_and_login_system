import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Body

from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User
from src.dependencies.services import get_admin_management_service
from src.schemas.admin import RegAdminData
from src.services.admin_service.admin_management_service import AdminManagementService

router = APIRouter(
    prefix="/admin/admins",
    tags=["admins"],
)


@router.post("/")
@require_permission("admin", "write")
async def create_admin(data: Annotated[RegAdminData, Body()],
                       current_user: Annotated[User, Depends(get_current_user)],
                       session: Annotated[AdminManagementService, Depends(get_admin_management_service)]) -> dict:
    await session.create_admin(data)
    logging.info(f"Admin: {current_user.id} created an admin")
    return {"message": "Admin created"}


@router.put("/add/{user_id}")
@require_permission("admin", "add")
async def add_admin(user_id: int, current_user: Annotated[User, Depends(get_current_user)],
                    session: Annotated[AdminManagementService, Depends(get_admin_management_service)]) -> dict:
    await session.make_admin(user_id)
    logging.info(f"Admin: {current_user.id} made user: {user_id} is admin")
    return {"message": "Admin added"}


@router.get("/")
@require_permission("admin", "read")
async def get_all_admins(current_user: Annotated[User, Depends(get_current_user)],
                         service: Annotated[AdminManagementService, Depends(get_admin_management_service)]) -> dict:
    result = await service.get_all_admins()
    logging.info(f"Admin: {current_user.id} get admins list")
    return result


@router.put("/remove/{user_id}")
@require_permission("admin", "remove")
async def remove_admin(user_id: int, current_user: Annotated[User, Depends(get_current_user)],
                       session: Annotated[AdminManagementService, Depends(get_admin_management_service)]) -> dict:
    await session.remove_admin(user_id)
    logging.info(f"Admin: {current_user.id} removed admin rights from user: {user_id}")
    return {"message": "Admin removed"}
