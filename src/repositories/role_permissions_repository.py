from sqlalchemy import insert, select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import RolePermission


class RolePermissionsRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def connect_repo(self, role_ids: int | list[int], permission_ids: int | list[int]) -> None:
        if isinstance(role_ids, int):
            role_ids = [role_ids]
        if isinstance(permission_ids, int):
            permission_ids = [permission_ids]

        values = [{"role_id": r, "permission_id": p} for r in role_ids for p in permission_ids]
        await self.session.execute(insert(RolePermission).values(values))

    async def get_connections_repo(self, role_ids: int | list[int] | None = None,
                                   permission_ids: int | list[int] | None = None) -> list[RolePermission]:
        stmt = select(RolePermission)
        if role_ids is not None:
            if isinstance(role_ids, int):
                role_ids = [role_ids]
            stmt = stmt.where(RolePermission.role_id.in_(role_ids))
        if permission_ids is not None:
            if isinstance(permission_ids, int):
                permission_ids = [permission_ids]
            stmt = stmt.where(RolePermission.permission_id.in_(permission_ids))
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def disconnect_repo(self, role_ids: int | list[int], permission_ids: int | list[int]) -> bool:
        if isinstance(role_ids, int):
            role_ids = [role_ids]
        if isinstance(permission_ids, int):
            permission_ids = [permission_ids]

        result = await self.session.execute(
            delete(RolePermission).where(
                RolePermission.role_id.in_(role_ids),
                RolePermission.permission_id.in_(permission_ids)
            )
        )
        return result.rowcount == 0

    async def get_all_role_permission_repo(self) -> list[RolePermission]:
        results = await self.session.execute(
            select(RolePermission)
        )
        role_permissions = results.scalars().all()
        if role_permissions:
            return role_permissions
        return []

    async def disconnect_all_role_permission_repo(self) -> bool:
        result = await self.session.execute(
            delete(RolePermission)
        )
        return result.rowcount == 0

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()
