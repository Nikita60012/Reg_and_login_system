from sqlalchemy.exc import SQLAlchemyError

from src.exceptions.system_errors import internal_server_error
from src.exceptions.resource_errors import token_not_found, tokens_not_found
from src.schemas.token import FullTokenData
from src.repositories.token_repository import TokenRepository


class TokenManagementService:
    def __init__(self, token_repo: TokenRepository):
        self.token_repo = token_repo

    async def get_token(self, token_id: int) -> dict:
        try:
            result = await self.token_repo.get_token(token_id=token_id)
            if result is None:
                token_not_found()
            return {"token": FullTokenData.model_validate(result)}
        except SQLAlchemyError as e:
            await self.token_repo.rollback()
            internal_server_error(e)

    async def get_all_tokens(self) -> dict:
        try:
            tokens = await self.token_repo.get_all_tokens_repo()
            if not tokens:
                tokens_not_found()
            return {"tokens": [FullTokenData.model_validate(token)
                               for token in tokens]}
        except SQLAlchemyError as e:
            await self.token_repo.rollback()
            internal_server_error(e)

    async def delete_token(self, token_id: int) -> None:
        try:
            if await self.token_repo.delete_tokens_repo(token_id=token_id):
                token_not_found()
            await self.token_repo.commit()
        except SQLAlchemyError as e:
            await self.token_repo.rollback()
            internal_server_error(e)

    async def delete_tokens(self, token_ids: list[int]) -> None:
        try:
            if await self.token_repo.delete_tokens_by_ids_repo(token_ids):
                tokens_not_found()
            await self.token_repo.commit()
        except SQLAlchemyError as e:
            await self.token_repo.rollback()
            internal_server_error(e)

    async def delete_all_tokens(self) -> None:
        try:
            if await self.token_repo.delete_all_tokens_repo():
                tokens_not_found()
            await self.token_repo.commit()
        except SQLAlchemyError as e:
            await self.token_repo.rollback()
            internal_server_error(e)
