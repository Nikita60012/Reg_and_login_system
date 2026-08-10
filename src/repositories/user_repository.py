from sqlalchemy import select, insert, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import User
from src.schemas.user import RegUserData, UserData


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def email_exists_repo(self, email: str) -> bool:
        result = await self.session.execute(
            select(User.id).where(User.email == email)
        )
        return result.scalar_one_or_none() is not None

    async def create_user_repo(self, user_data: RegUserData, hashed_password: str) -> int:
        result = await self.session.execute(
            insert(User).values(name=user_data.name, surname=user_data.surname,
                                patronym=user_data.patronym, email=user_data.email,
                                password=hashed_password).returning(User.id)
        )
        return result.scalar()

    async def get_user_by_email_repo(self, email: str) -> User:
        result = await self.session.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()

    async def get_user_by_id_repo(self, user_id: int) -> User:
        result = await self.session.execute(
            select(User).where(User.id == user_id)
        )
        return result.scalar_one_or_none()

    async def get_user_pass_repo(self, user_id: int) -> str:
        result = await self.session.execute(
            select(User.password).where(User.id == user_id)
        )
        return result.scalar_one_or_none()

    async def upd_user_data_repo(self, user_id: int, user_data: UserData) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(name=user_data.name, surname=user_data.surname,
                                                          email=user_data.email, patronym=user_data.patronym, )
        )

    async def update_pass_repo(self, user_id: int, password: str) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(password=password)
        )

    async def deactivate_user_repo(self, user_id: int):
        await self.session.execute(
            update(User).where(User.id == user_id).values(is_active=False)
        )

    async def rollback(self) -> None:
        await self.session.rollback()

    async def commit(self) -> None:
        await self.session.commit()
