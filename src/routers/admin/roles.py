import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Body, Query

from src.services.admin_service.role_management_service import RoleManagementService
from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User
from src.schemas.role import RoleData
from src.dependencies.services import get_role_management_service

router = APIRouter(
    prefix="/admin/roles",
    tags=["admin_roles"],
)


@router.post("/")
@require_permission("role", "write")
async def create_role(role: Annotated[RoleData, Body()], current_user: Annotated[User, Depends(get_current_user)],
                      service: RoleManagementService = Depends(get_role_management_service)) -> dict:
    await service.create_role(role)
    logging.info(f"Admin: {current_user.id} created role: {role.name}")
    return {"message": "Role created"}


@router.get("/{role_id}")
@require_permission("role", "read")
async def get_role(role_id: int, current_user: Annotated[User, Depends(get_current_user)],
                   service: RoleManagementService = Depends(get_role_management_service)) -> dict:
    result = await service.get_role(role_id)
    logging.info(f"Admin: {current_user.id} get role into: {role_id}")
    return result


@router.get("/")
@require_permission("role", "read")
async def get_all_roles(current_user: Annotated[User, Depends(get_current_user)],
                        service: RoleManagementService = Depends(get_role_management_service)) -> dict:
    result = await service.get_all_roles()
    logging.info(f"Admin: {current_user.id} get roles list")
    return result


@router.put("/{role_id}")
@require_permission("role", "update")
async def update_role(role_id: int, role: Annotated[RoleData, Body()],
                      current_user: Annotated[User, Depends(get_current_user)],
                      service: RoleManagementService = Depends(get_role_management_service)) -> dict:
    await service.update_role(role_id, role)
    logging.info(f"Admin: {current_user.id} updated role: {role_id}")
    return {"message": "Role updated"}


@router.delete("/{role_id}")
@require_permission("role", "delete")
async def delete_role(role_id: int, current_user: Annotated[User, Depends(get_current_user)],
                      service: RoleManagementService = Depends(get_role_management_service)) -> dict:
    await service.delete_role(role_id)
    logging.info(f"Admin: {current_user.id} deleted role: {role_id}")
    return {"message": "Role deleted"}


@router.delete("/")
@require_permission("role", "delete")
async def delete_roles(role_ids: Annotated[list[int], Query(description="Список ID ролей для удаления")],
                       current_user: Annotated[User, Depends(get_current_user)],
                       service: RoleManagementService = Depends(get_role_management_service)) -> dict:
    await service.delete_roles(role_ids)
    logging.info(f"Admin: {current_user.id} deleted roles: {role_ids}")
    return {"message": "Roles deleted"}


@router.delete("/all")
@require_permission("role", "delete")
async def delete_all_roles(current_user: Annotated[User, Depends(get_current_user)],
                           service: RoleManagementService = Depends(get_role_management_service)) -> dict:
    await service.delete_all_roles()
    logging.info(f"Admin: {current_user.id} deleted all roles")
    return {"message": "All roles deleted"}
