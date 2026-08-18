from sqlalchemy import select, insert, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.models import Role
from src.schemas.admin import RegAdminData
from src.models import User
from src.schemas.user import RegUserData, UserData, ChangeUserRole


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_user_status_repo(self, email: str) -> bool:
        result = await self.session.execute(
            select(User.is_active).where(User.email == email)
        )
        return result.scalar_one_or_none()

    async def create_admin_repo(self, data: RegAdminData, hashed_password: str) -> None:
        await self.session.execute(
            insert(User).values(name=data.name, surname=data.surname,
                                patronym=data.patronym, email=data.email,
                                password=hashed_password, is_superuser=data.is_superuser)
        )

    async def create_user_repo(self, data: RegUserData, hashed_password: str) -> int:
        result = await self.session.execute(
            insert(User).values(name=data.name, surname=data.surname,
                                patronym=data.patronym, email=data.email,
                                password=hashed_password).returning(User.id)
        )
        return result.scalar()

    async def make_admin_repo(self, user_id: int) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(is_superuser=True)
        )

    async def get_all_admins_repo(self) -> list[User]:
        result = await self.session.execute(
            select(User).where(User.is_superuser == True)
        )
        admins = result.scalars().all()
        if admins:
            return admins
        return []

    async def get_user_with_role_and_permissions(self, user_id: int) -> User:
        result = await self.session.execute(
            select(User)
            .where(User.id == user_id)
            .options(
                selectinload(User.role).selectinload(Role.permissions)
            )
        )
        return result.scalar_one_or_none()

    async def get_user_repo(self, user_id: int = None, email: str = None) -> User:
        result = None
        if user_id is not None:
            result = await self.session.execute(
                select(User).where(User.id == user_id)
            )
        elif email is not None:
            result = await self.session.execute(
                select(User).where(User.email == email)
            )
        return result.scalar_one_or_none() if result is not None else result

    async def get_all_users_repo(self) -> list[User]:
        results = await self.session.execute(
            select(User)
        )
        users = results.scalars().all()
        if users:
            return users
        return []

    async def get_user_pass_repo(self, user_id: int) -> str:
        result = await self.session.execute(
            select(User.password).where(User.id == user_id)
        )
        return result.scalar_one_or_none()

    async def upd_user_data_repo(self, user_id: int, data: UserData) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(name=data.name, surname=data.surname,
                                                          patronym=data.patronym, email=data.email)
        )

    async def change_user_role_repo(self, data: ChangeUserRole) -> None:
        await self.session.execute(
            update(User).where(User.id == data.id).values(role_id=data.role_id)
        )

    async def update_pass_repo(self, user_id: int, password: str) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(password=password)
        )

    async def remove_admin(self, user_id: int) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(is_superuser=False)
        )

    async def deactivate_user_repo(self, user_id: int) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(is_active=False)
        )

    async def deactivate_all_users_repo(self) -> None:
        await self.session.execute(
            update(User).values(is_active=False)
        )

    async def restore_user_repo(self, user_id: int) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(is_active=True)
        )

    async def restore_all_users_repo(self) -> None:
        await self.session.execute(
            update(User).values(is_active=True)
        )

    async def rollback(self) -> None:
        await self.session.rollback()

    async def commit(self) -> None:
        await self.session.commit()
