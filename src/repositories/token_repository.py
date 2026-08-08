from typing import Optional

from sqlalchemy import insert, delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from models import Token
from schemas.ref_token import RefToken


class TokenRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_ref_token(self, token_data: RefToken) -> None:
        await self.session.execute(
            insert(Token).values(user_id=token_data.user_id, token=token_data.token,
                                 expire=token_data.expire, created=token_data.created)
        )

    async def get_ref_token(self, token: str) -> Optional[Token]:
        result = await self.session.execute(
            select(Token).where(Token.token == token)
        )
        return result.scalar_one_or_none()

    async def delete_all_user_tokens(self, user_id: int) -> None:
        await self.session.execute(
            delete(Token).where(Token.user_id == user_id)
        )

    async def del_user_token(self, user_id: int, token: str) -> bool:
        result = await self.session.execute(
            delete(Token).where(Token.user_id == user_id, Token.token == token)
        )
        return result.rowcount == 0


    async def get_all_user_tokens(self) -> list[Token]:
        pass

    async def rollback(self) -> None:
        await self.session.rollback()

    async def commit(self) -> None:
        await self.session.commit()
