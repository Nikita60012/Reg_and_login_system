from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from src.exceptions.system_errors import internal_server_error
from src.exceptions.validation_errors import some_permissions_not_found, one_permission_not_found, some_roles_not_found, \
    role_permission_connection_already_exists
from src.exceptions.resource_errors import resource_not_found, resources_not_found
from src.repositories.permission_repository import PermissionRepository
from src.repositories.role_permissions_repository import RolePermissionsRepository
from src.schemas.role_permissions import RolePermissionData, RolePermissionsData, RolesPermissionData
from src.repositories.role_repository import RoleRepository


class RolePermissionService:
    def __init__(self, role_repo: RoleRepository, permission_repo: PermissionRepository,
                 role_permissions_repo: RolePermissionsRepository):
        self.role_repo = role_repo
        self.permission_repo = permission_repo
        self.role_permissions_repo = role_permissions_repo

    async def connect_role_permission(self, data: RolePermissionData) -> None:
        try:
            if await self.role_repo.get_role_repo(role_id=data.role_id) is None:
                resource_not_found("Role", data.role_id)
            if await self.permission_repo.get_permission_repo(perm_id=data.permission_id) is None:
                resource_not_found("Permission", data.permission_id)
            await self.role_permissions_repo.connect_repo(data.role_id, data.permission_id)
            await self.role_permissions_repo.commit()
        except IntegrityError:
            await self.role_permissions_repo.rollback()
            role_permission_connection_already_exists(data.role_id, data.permission_id)
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def connect_role_permissions(self, data: RolePermissionsData) -> None:
        try:
            if await self.role_repo.get_role_repo(role_id=data.role_id) is None:
                resource_not_found("Role", data.role_id)
            result = await self.permission_repo.check_permissions_exist(perm_ids=data.permission_ids)
            if not result["exists"]:
                resources_not_found("Permissions")
            elif len(result["missing"]) > 1:
                some_permissions_not_found(result["missing"])
            elif len(result["missing"]) == 1:
                one_permission_not_found(result["missing"][0])
            await self.role_permissions_repo.connect_repo(data.role_id, data.permission_ids)
            await self.role_permissions_repo.commit()
        except IntegrityError:
            await self.role_permissions_repo.rollback()
            role_permission_connection_already_exists(data.role_id, data.permission_id)
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def connect_roles_permission(self, data: RolesPermissionData) -> None:
        try:
            result = await self.role_repo.check_role_exists(role_ids=data.role_ids)
            if not result["exists"]:
                resources_not_found("Roles")
            elif len(result["missing"]) > 1:
                some_roles_not_found(result["missing"])
            elif len(result["missing"]) == 1:
                one_permission_not_found(result["missing"][0])
            if await self.permission_repo.get_permission_repo(perm_id=data.perm_id) is None:
                resource_not_found("Permission", data.perm_id)
            await self.role_permissions_repo.connect_repo(data.role_ids, data.permission_id)
            await self.role_permissions_repo.commit()
        except IntegrityError:
            await self.role_permissions_repo.rollback()
            role_permission_connection_already_exists(data.role_id, data.permission_id)
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def get_role_permissions(self, role_id: int) -> dict:
        try:
            if await self.role_repo.get_role_repo(role_id=role_id) is None:
                resource_not_found("Role", role_id)
            results = await self.role_permissions_repo.get_connections_repo(role_ids=role_id)
            if not results:
                resources_not_found("Permissions")
            return {"role_id": role_id,
                    "permissions": [role_permission.permission_id
                                    for role_permission in results]}
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def get_roles_permission(self, permission_id: int) -> dict:
        try:
            if await self.permission_repo.get_permission_repo(perm_id=permission_id) is None:
                resource_not_found("Permission", permission_id)
            roles_permission = await self.role_permissions_repo.get_connections_repo(permission_ids=permission_id)
            if not roles_permission:
                resources_not_found("Roles")
            return {"role_id": [role_permission.role_id for role_permission in roles_permission],
                    "permissions": permission_id}
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def get_all_roles_permissions(self) -> dict:
        try:
            roles_permissions = await self.role_permissions_repo.get_connections_repo()
            if not roles_permissions:
                resources_not_found("Roles or Permissions")
            return {"roles_permissions": [{"role_id": role_permission.role_id,
                                           "permission_id": role_permission.permission_id}
                                          for role_permission in roles_permissions]}
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def disconnect_role_permission(self, data: RolePermissionData) -> None:
        try:
            if await self.role_permissions_repo.disconnect_repo(data.role_id, data.permission_id):
                resource_not_found("Role or Permission",
                                   f"role: {data.role_id}, permission: {data.permission_id}")
            await self.role_permissions_repo.commit()
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def disconnect_role_permissions(self, data: RolePermissionsData) -> None:
        try:
            if await self.role_permissions_repo.disconnect_repo(data.role_id, data.permission_ids):
                resources_not_found("Role or Permissions")
            await self.role_permissions_repo.commit()
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def disconnect_roles_permission(self, data: RolesPermissionData) -> None:
        try:
            if await self.role_permissions_repo.disconnect_repo(data.role_ids, data.permission_id):
                resources_not_found("Roles or Permission")
            await self.role_permissions_repo.commit()
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)

    async def disconnect_all_roles_permissions(self) -> None:
        try:
            if await self.role_permissions_repo.disconnect_all_role_permission_repo():
                resources_not_found("Roles or Permissions")
            await self.role_permissions_repo.commit()
        except SQLAlchemyError as e:
            await self.role_permissions_repo.rollback()
            internal_server_error(e)
