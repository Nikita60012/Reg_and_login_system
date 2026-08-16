import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Body

from src.services.admin_service.role_permission_service import RolePermissionService
from src.schemas.role_permissions import RolePermissionData, RolePermissionsData, RolesPermissionData
from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User
from src.dependencies.services import get_role_permissions_service

router = APIRouter(
    prefix="/admin/role_permissions",
    tags=["role_permissions"],
)


@router.post("/role_permission")
@require_permission("role_permission", "write")
async def connect_role_permission(data: Annotated[RolePermissionData, Body()],
                                  current_user: User = Depends(get_current_user),
                                  service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    await service.connect_role_permission(data)
    logging.info(f"User: {current_user.id} connected role: {data.role_id} with permission: {data.permission_id}")
    return {"message": "Role and permission are connected"}


@router.post("/role_permissions")
@require_permission("role_permission", "write")
async def connect_role_permissions(data: Annotated[RolePermissionsData, Body()],
                                   current_user: User = Depends(get_current_user),
                                   service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    await service.connect_role_permissions(data)
    logging.info(f"User: {current_user.id} connected role: {data.role_id} with permissions {data.permission_ids}")
    return {"message": "Role and permissions are connected"}


@router.post("/roles_permission")
@require_permission("role_permission", "write")
async def connect_roles_permission(data: Annotated[RolesPermissionData, Body()],
                                   current_user: User = Depends(get_current_user),
                                   service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    await service.connect_roles_permission(data)
    logging.info(f"User: {current_user.id} connected roles: {data.role_ids} with permission {data.permission_id}")
    return {"message": "Roles and permission are connected"}


@router.get("/role_permissions/{role_id}")
@require_permission("role_permission", "read")
async def get_role_permissions(role_id: int, current_user: User = Depends(get_current_user),
                               service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    result = await service.get_role_permissions(role_id)
    logging.info(f"User: {current_user.id} get all role: {role_id} connection list")
    return result


@router.get("/roles_permission/{perm_id}")
@require_permission("role_permission", "read")
async def get_roles_permission(perm_id: int, current_user: User = Depends(get_current_user),
                               service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    result = await service.get_roles_permission(perm_id)
    logging.info(f"User: {current_user.id} get all permission: {perm_id} connection list")
    return result


@router.get("/")
@require_permission("role_permission", "read")
async def get_all_role_permissions(current_user: User = Depends(get_current_user),
                                   service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    result = await service.get_all_roles_permissions()
    logging.info(f"User: {current_user.id} get all roles permissions connection list")
    return result


@router.delete("/role_permission")
@require_permission("role_permission", "delete")
async def disconnect_role_permission(data: Annotated[RolePermissionData, Body()],
                                     current_user: User = Depends(get_current_user),
                                     service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    await service.disconnect_role_permission(data)
    logging.info(f"User: {current_user.id} disconnected role: {data.role_id} with permission {data.permission_id}")
    return {"message": "Role and permission are disconnected"}


@router.delete("/role_permissions")
@require_permission("role_permission", "delete")
async def disconnect_role_permissions(data: Annotated[RolePermissionsData, Body()],
                                      current_user: User = Depends(get_current_user),
                                      service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    await service.disconnect_role_permissions(data)
    logging.info(f"User: {current_user.id} disconnected role: {data.role_id} with permissions {data.permission_ids}")
    return {"message": "Role and permissions are disconnected"}


@router.delete("/roles_permission")
@require_permission("role_permission", "delete")
async def disconnect_roles_permission(data: Annotated[RolesPermissionData, Body()],
                                      current_user: User = Depends(get_current_user),
                                      service: RolePermissionService = Depends(get_role_permissions_service)) -> dict:
    await service.disconnect_roles_permission(data)
    logging.info(f"User: {current_user.id} disconnected roles: {data.role_ids} with permissions {data.permission_id}")
    return {"message": "Roles and permission are disconnected"}


@router.delete("/")
@require_permission("role_permission", "delete")
async def disconnect_all_roles_permissions(current_user: User = Depends(get_current_user),
                                           service: RolePermissionService = Depends(
                                               get_role_permissions_service)) -> dict:
    await service.disconnect_all_roles_permissions()
    logging.info(f"User: {current_user.id} disconnected all roles permissions")
    return {"message": "All roles permissions are disconnected"}
