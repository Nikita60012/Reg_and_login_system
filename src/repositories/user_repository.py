from typing import Optional

from sqlalchemy import select, insert, update, delete
from sqlalchemy.ext.asyncio import AsyncSession

from models import User
from schemas.user import RegUserData, UserData


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def email_exists(self, email: str) -> bool:
        result = await self.session.execute(
            select(User.id).where(User.email == email)
        )
        return result.scalar_one_or_none() is not None

    async def get_user_by_email(self, email: str) -> Optional[User]:
        result = await self.session.execute(
            select(User).where(User.email == email)
        )
        return result.one_or_none()

    async def get_user_by_id(self, user_id: int) -> Optional[User]:
        result = await self.session.execute(
            select(User).where(User.id == user_id)
        )
        return result.one_or_none()

    async def get_user_pass(self, user_id: int) -> str:
        result = await self.session.execute(
            select(User.password).where(User.id == user_id)
        )
        return result.scalar()

    async def register_user(self, user_data: RegUserData, hashed_password: str) -> int:
        result = await self.session.execute(
            insert(User).values(name=user_data.name, surname=user_data.surname,
                                patronym=user_data.patronym, email=user_data.email,
                                password=hashed_password).returning(User.id)
        )
        return result.scalar()

    async def upd_user_data(self, user_id: int, user_data: UserData) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(name=user_data.name, surname=user_data.surname,
                                                          email=user_data.email, patronym=user_data.patronym, )
        )

    async def upd_pass(self, user_id: int, password: str) -> None:
        await self.session.execute(
            update(User).where(User.id == user_id).values(password=password)
        )

    async def delete_user(self, user_id: int) -> bool:
        result = await self.session.execute(
            delete(User).where(User.id == user_id)
        )
        return result.rowcount == 0

    async def rollback(self) -> None:
        await self.session.rollback()

    async def commit(self) -> None:
        await self.session.commit()
