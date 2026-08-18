import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Body, Query

from src.services.admin_service.permission_management_service import PermissionManagementService
from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User
from src.schemas.permission import PermissionData
from src.dependencies.services import get_permission_management_service

router = APIRouter(prefix="/admin/permissions",
                   tags=["admin_permissions"])


@router.post("/")
@require_permission("permission", "write")
async def create_permission(data: Annotated[PermissionData, Body()],
                            current_user: Annotated[User, Depends(get_current_user)],
                            service: Annotated[PermissionManagementService,
                            Depends(get_permission_management_service)]) -> dict:
    await service.create_permission(data=data)
    logging.info(f"Admin: {current_user.id} created a permission: {data.name}")
    return {"message": "Permission created"}


@router.get("/{perm_id}")
@require_permission("permission", "read")
async def get_permission(perm_id: int, current_user: Annotated[User, Depends(get_current_user)],
                         service: Annotated[PermissionManagementService,
                         Depends(get_permission_management_service)]) -> dict:
    result = await service.get_permission(perm_id)
    logging.info(f"Admin: {current_user.id} get permission: {perm_id}")
    return result


@router.get("/")
@require_permission("permission", "read")
async def get_all_permissions(current_user: Annotated[User, Depends(get_current_user)],
                              service: Annotated[PermissionManagementService,
                              Depends(get_permission_management_service)]) -> dict:
    result = await service.get_all_permissions()
    logging.info(f"Admin: {current_user.id} get permissions list")
    return result


@router.put("/{perm_id}")
@require_permission("permission", "write")
async def update_permission(perm_id: int, data: PermissionData,
                            current_user: Annotated[User, Depends(get_current_user)],
                            service: Annotated[PermissionManagementService,
                            Depends(get_permission_management_service)]) -> dict:
    await service.update_permission(perm_id, data)
    logging.info(f"Admin: {current_user.id} update permission: {perm_id}")
    return {"message": "Permission updated"}


@router.delete("/{perm_id}")
@require_permission("permission", "delete")
async def delete_permission(perm_id: int, current_user: Annotated[User, Depends(get_current_user)],
                            service: Annotated[PermissionManagementService,
                            Depends(get_permission_management_service)]) -> dict:
    await service.delete_permission(perm_id)
    logging.info(f"Admin: {current_user.id} delete permission: {perm_id}")
    return {"message": "Permission deleted"}


@router.delete("/")
@require_permission("permission", "delete")
async def delete_permissions(perm_ids: Annotated[list[int], Query(description="Список ID прав для удаления")],
                             current_user: Annotated[User, Depends(get_current_user)],
                             service: Annotated[PermissionManagementService,
                             Depends(get_permission_management_service)]) -> dict:
    await service.delete_permissions(perm_ids)
    logging.info(f"Admin: {current_user.id} delete permissions: {perm_ids}")
    return {"message": "Permissions deleted"}


@router.delete("/all")
@require_permission("permission", "delete")
async def delete_all_permissions(current_user: Annotated[User, Depends(get_current_user)],
                                 service: Annotated[PermissionManagementService,
                                 Depends(get_permission_management_service)]) -> dict:
    await service.delete_all_permissions()
    logging.info(f"Admin: {current_user.id} delete all permissions")
    return {"message": "Permissions deleted"}
