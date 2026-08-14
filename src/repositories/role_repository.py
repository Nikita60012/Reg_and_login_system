from sqlalchemy import insert, update, select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import Role
from src.schemas.role import RoleData


class RoleRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def check_role_exists(self, role_ids: list[int]) -> dict:
        result = await self.session.execute(
            select(Role.id).where(Role.id.in_(role_ids))
        )
        existing_ids = result.scalars().all()
        missing_ids = list(set(role_ids) - set(existing_ids))

        return {
            "exists": len(missing_ids) == 0,
            "missing": missing_ids
        }

    async def create_role_repo(self, role: RoleData) -> None:
        await self.session.execute(
            insert(Role).values(name=role.name, description=role.description)
        )

    async def get_role_repo(self, role_id: int = None, name: str = None) -> Role:
        result = None
        if role_id is not None:
            result = await self.session.execute(
                select(Role).where(Role.id == role_id)
            )
        elif name is not None:
            result = await self.session.execute(
                select(Role).where(Role.name == name)
            )
        return result.scalar() if result is not None else result

    async def get_all_roles_repo(self) -> list[Role]:
        results = await self.session.execute(
            select(Role)
        )
        roles = results.scalars().all()
        if roles:
            return roles
        return []

    async def update_role_repo(self,role_id: int, role: RoleData) -> None:
        await self.session.execute(
            update(Role).where(Role.id == role_id)
            .values(name=role.name, description=role.description)
        )

    async def delete_role_repo(self, role_id: int) -> bool:
        result = await self.session.execute(
            delete(Role).where(Role.id == role_id)
        )
        return result.rowcount == 0

    async def delete_roles_repo(self, role_ids) -> bool:
        result = await self.session.execute(
            delete(Role).where(Role.id.in_(role_ids))
        )
        return result.rowcount == 0

    async def delete_all_roles_repo(self) -> bool:
        result = await self.session.execute(
            delete(Role)
        )
        return result.rowcount == 0

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()
