from sqlalchemy import insert, update, select
from sqlalchemy.ext.asyncio import AsyncSession

from schemas.user import UserInfo
from src.models import User
from src.schemas.admin import RegAdminData


class AdminRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_admin_repo(self, data: RegAdminData, hashed_password: str) -> None:
        await self.session.execute(
            insert(User).values(name=data.name, surname=data.surname,
                                email=data.email, password=hashed_password,
                                is_superuser=data.is_superuser, patronym=data.patronym)
        )

    async def make_admin_repo(self, user_id: int) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(is_superuser=True)
        )

    async def remove_admin(self, user_id: int) -> None:
        await self.session.execute(
            update(User.is_superuser).where(User.id == user_id).values(is_superuser=False)
        )

    async def get_users_repo(self) -> list[UserInfo]:
        result = await self.session.execute(
            select(User)
        )
        users = result.scalars().all()
        return [
            UserInfo(
                id=user.id, name=user.name,
                surname=user.surname, patronym=user.patronym,
                email=user.email, is_active=user.is_active,
                is_superuser=user.is_superuser
            )
            for user in users
        ]

    async def commit(self):
        await self.session.commit()

    async def rollback(self):
        await self.session.rollback()
