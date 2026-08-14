from datetime import datetime, timezone
from sqlalchemy import insert, delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import Token
from src.schemas.token import TokenData


class TokenRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_token_repo(self, data: TokenData) -> None:
        await self.session.execute(
            insert(Token).values(user_id=data.user_id, token=data.token,
                                 expire=data.expire, created=data.created)
        )

    async def get_all_tokens_repo(self) -> list[Token]:
        result = await self.session.execute(
            select(Token)
        )
        tokens = result.scalars().all()
        if tokens:
            return tokens
        return []

    async def get_token(self, token_id: int = None, token: str = None) -> Token:
        result = None
        if token_id:
            result = await self.session.execute(
                select(Token).where(Token.id == token_id)
            )
        elif token:
            result = await self.session.execute(
                select(Token).where(Token.token == token)
            )
        return result.scalar_one_or_none() if result is not None else result

    async def delete_all_user_expired_tokens_repo(self, user_id: int) -> None:
        await self.session.execute(
            delete(Token).where(Token.user_id == user_id,
                                Token.expire < datetime.now(timezone.utc))
        )

    async def delete_tokens_repo(self, user_id: int = None, token: str = None,
                                 token_id: int = None) -> bool:
        result = None
        if user_id is not None:
            result = await self.session.execute(
                delete(Token).where(Token.user_id == user_id)
            )
        elif user_id is not None and token is not None:
            result = await self.session.execute(
                delete(Token).where(Token.user_id == user_id, Token.token == token)
            )
        elif token_id is not None:
            result = await self.session.execute(
                delete(Token).where(Token.id == token_id)
            )
        return result.rowcount == 0 if result is not None else True

    async def delete_tokens_by_ids_repo(self, token_ids: list[int]) -> bool:
        result = await self.session.execute(
            delete(Token).where(Token.id.in_(token_ids))
        )
        return result.rowcount == 0

    async def delete_all_old_tokens_repo(self, cutoff: datetime) -> None:
        await self.session.execute(
            delete(Token).where(Token.expire < cutoff)
        )

    async def delete_all_tokens_repo(self) -> bool:
        result = await self.session.execute(
            delete(Token)
        )
        return result.rowcount == 0

    async def rollback(self) -> None:
        await self.session.rollback()

    async def commit(self) -> None:
        await self.session.commit()
