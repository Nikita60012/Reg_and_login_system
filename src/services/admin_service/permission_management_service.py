from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from src.exceptions.system_errors import internal_server_error
from src.exceptions.resource_errors import resource_not_found, resources_not_found
from src.exceptions.validation_errors import permission_already_exists
from src.repositories.permission_repository import PermissionRepository
from src.schemas.permission import PermissionData, FullPermissionData


class PermissionManagementService:
    def __init__(self, permission_repo: PermissionRepository):
        self.permission_repo = permission_repo

    async def create_permission(self, data: PermissionData) -> None:
        try:
            if await self.permission_repo.get_permission_repo(name=data.name) is not None:
                permission_already_exists(name=data.name)
            await self.permission_repo.create_permission_repo(data=data)
            await self.permission_repo.commit()
        except IntegrityError:
            await self.permission_repo.rollback()
            permission_already_exists(name=data.name)
        except SQLAlchemyError as e:
            await self.permission_repo.rollback()
            internal_server_error(e)

    async def get_permission(self, perm_id: int) -> dict:
        try:
            result = await self.permission_repo.get_permission_repo(perm_id)
            if result is None:
                resource_not_found("Permission", perm_id)
            return {"permission": FullPermissionData.model_validate(result)}
        except SQLAlchemyError as e:
            await self.permission_repo.rollback()
            internal_server_error(e)

    async def get_all_permissions(self) -> dict:
        try:
            results = await self.permission_repo.get_all_permissions_repo()
            if not results:
                resources_not_found("Permissions")
            return {"permissions": [FullPermissionData.model_validate(permission)
                                    for permission in results]}
        except SQLAlchemyError as e:
            await self.permission_repo.rollback()
            internal_server_error(e)

    async def update_permission(self, perm_id: int, data: PermissionData) -> None:
        try:
            if await self.permission_repo.get_permission_repo(perm_id=perm_id) is None:
                resource_not_found("Permission", perm_id)
            await self.permission_repo.update_permission_repo(perm_id=perm_id, data=data)
            await self.permission_repo.commit()
        except SQLAlchemyError as e:
            await self.permission_repo.rollback()
            internal_server_error(e)

    async def delete_permission(self, perm_id: int) -> None:
        try:
            if await self.permission_repo.delete_permission_repo(perm_id=perm_id):
                resource_not_found("Permission")
            await self.permission_repo.commit()
        except SQLAlchemyError as e:
            await self.permission_repo.rollback()
            internal_server_error(e)

    async def delete_permissions(self, permissions_ids: list[int]) -> None:
        try:
            if await self.permission_repo.delete_permissions_repo(perm_ids=permissions_ids):
                resources_not_found("Permissions")
            await self.permission_repo.commit()
        except SQLAlchemyError as e:
            await self.permission_repo.rollback()
            internal_server_error(e)

    async def delete_all_permissions(self) -> None:
        try:
            if await self.permission_repo.delete_all_permissions_repo():
                resources_not_found("Permissions")
            await self.permission_repo.commit()
        except SQLAlchemyError as e:
            await self.permission_repo.rollback()
            internal_server_error(e)
