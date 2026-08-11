from datetime import datetime, timezone

from sqlalchemy import insert, delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import Token
from src.schemas.token import RefToken, TokenInfo


class TokenRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_token_repo(self, token_data: RefToken) -> None:
        await self.session.execute(
            insert(Token).values(user_id=token_data.user_id, token=token_data.token,
                                 expire=token_data.expire, created=token_data.created)
        )

    async def get_token_by_token_repo(self, token: str) -> Token:
        result = await self.session.execute(
            select(Token).where(Token.token == token)
        )
        return result.scalar_one_or_none()

    async def get_token_by_id_repo(self, token_id: int) -> Token:
        result = await self.session.execute(
            select(Token).where(Token.id == token_id)
        )
        return result.scalar_one_or_none()

    async def delete_all_user_expired_tokens_repo(self, user_id: int) -> None:
        await self.session.execute(
            delete(Token).where(Token.user_id == user_id,
                                Token.expire < datetime.now(timezone.utc))
        )

    async def delete_all_user_tokens_repo(self, user_id: int) -> None:
        await self.session.execute(
            delete(Token).where(Token.user_id == user_id)
        )

    async def delete_user_current_token_repo(self, user_id: int, token: str) -> bool:
        result = await self.session.execute(
            delete(Token).where(Token.user_id == user_id, Token.token == token)
        )
        return result.rowcount == 0

    async def delete_token_by_id_repo(self, token_id: int) -> bool:
        result = await self.session.execute(
            delete(Token).where(Token.id == token_id)
        )
        return result.rowcount == 0

    async def delete_old_tokens_repo(self, cutoff: datetime) -> None:
        await self.session.execute(
            delete(Token).where(Token.expire < cutoff)
        )

    async def get_tokens_repo(self) -> list[TokenInfo]:
        result = await self.session.execute(
            select(Token)
        )
        tokens = result.scalars().all()
        return [
            TokenInfo(id=token.id, user_id=token.user_id,
                      token=token.token, expire=token.expire,
                      created=token.created)
            for token in tokens
        ]

    async def rollback(self) -> None:
        await self.session.rollback()

    async def commit(self) -> None:
        await self.session.commit()
