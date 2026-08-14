from sqlalchemy import insert, select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import RolePermission
from src.schemas.role_permissions import RolePermissionData, RolePermissionsData, RolesPermissionData


class RolePermissionsRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def connect_role_permission_repo(self, data: RolePermissionData) -> None:
        await self.session.execute(
            insert(RolePermission).values(role_id=data.role_id, permission_id=data.permission_id)
        )

    async def connect_role_permissions_repo(self, data: RolePermissionsData) -> None:
        await self.session.execute(
            insert(RolePermission).values([{"role_id": data.role_id, "permission_id": perm_id}
                                           for perm_id in data.permission_ids])
        )

    async def connect_roles_permission_repo(self, data: RolesPermissionData) -> None:
        await self.session.execute(
            insert(RolePermission).values([{"role_id": role_id, "permission_id": data.permission_id}
                                           for role_id in data.role_ids])
        )

    async def get_all_role_permission_repo(self) -> list[RolePermission]:
        results = await self.session.execute(
            select(RolePermission)
        )
        role_permissions = results.scalars().all()
        if role_permissions:
            return role_permissions
        return []

    async def get_role_permissions_repo(self, role_id: int) -> list[RolePermission]:
        results = await self.session.execute(
            select(RolePermission).where(RolePermission.role_id == role_id)
        )
        role_permissions = results.scalars().all()
        if role_permissions:
            return role_permissions
        return []

    async def get_roles_permission_repo(self, perm_id: int) -> list[RolePermission]:
        results = await self.session.execute(
            select(RolePermission).where(RolePermission.permission_id == perm_id)
        )
        role_permissions = results.scalars().all()
        if role_permissions:
            return role_permissions
        return []

    async def disconnect_role_permission_repo(self, data: RolePermissionData) -> bool:
        result = await self.session.execute(
            delete(RolePermission).where(role_id=data.role_id, permission_id=data.permission_id)
        )
        return result.rowcount == 0

    async def disconnect_role_permissions_repo(self, data: RolePermissionsData) -> bool:
        result = await self.session.execute(
            delete(RolePermission).where([{"role_id": data.role_id, "permission_id": perm_id}
                                          for perm_id in data.permission_ids])
        )
        return result.rowcount == 0

    async def disconnect_roles_permission_repo(self, data: RolesPermissionData) -> bool:
        result = await self.session.execute(
            delete(RolePermission).where([{"role_id": role_id, "permission_id": data.permission_id}
                                          for role_id in data.role_ids])
        )
        return result.rowcount == 0

    async def disconnect_all_role_permission_repo(self) -> bool:
        result = await self.session.execute(
            delete(RolePermission)
        )
        return result.rowcount == 0

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()
