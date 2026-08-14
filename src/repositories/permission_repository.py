from sqlalchemy import insert, update, select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import Permission
from src.schemas.permission import PermissionData


class PermissionRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def check_permissions_exist(self, perm_ids: list[int]) -> dict:
        result = await self.session.execute(
            select(Permission.id).where(Permission.id.in_(perm_ids))
        )
        existing_ids = result.scalars().all()
        missing_ids = list(set(perm_ids) - set(existing_ids))

        return {
            "exists": len(missing_ids) == 0,
            "missing": missing_ids
        }

    async def create_permission_repo(self, data: PermissionData) -> None:
        await self.session.execute(
            insert(Permission).values(name=data.name, resource=data.resource,
                                      action=data.action, description=data.description)
        )

    async def get_permission_repo(self, perm_id: int = None, name: str = None) -> Permission:
        result = None
        if perm_id is not None:
            result = await self.session.execute(
                select(Permission).where(Permission.id == perm_id)
            )
        elif name is not None:
            result = await self.session.execute(
                select(Permission).where(Permission.name == name)
            )
        return result.scalar() if result is not None else result

    async def get_all_permissions_repo(self) -> list[Permission]:
        results = await self.session.execute(
            select(Permission)
        )
        permissions = results.scalars().all()
        if permissions:
            return permissions
        return []

    async def update_permission_repo(self, perm_id: int, data: PermissionData) -> None:
        await self.session.execute(
            update(Permission).where(Permission.id == perm_id)
            .values(name=data.name, resource=data.resource,
                    action=data.action, description=data.description)
        )

    async def delete_permission_repo(self, perm_id: int) -> bool:
        result = await self.session.execute(
            delete(Permission).where(Permission.id == perm_id)
        )
        return result.rowcount == 0

    async def delete_permissions_repo(self, perm_ids: list[int]) -> bool:
        result = await self.session.execute(
            delete(Permission).where(Permission.id.in_(perm_ids))
        )
        return result.rowcount == 0

    async def delete_all_permissions_repo(self) -> bool:
        result = await self.session.execute(
            delete(Permission)
        )
        return result.rowcount == 0

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()
