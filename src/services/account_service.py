from datetime import datetime, timedelta, timezone

from src.models import User
from src.schemas.token import TokenData
from src.schemas.user import AuthData
from src.core.api_config import REFRESH_TOKEN_EXPIRE_DAYS
from src.core.security import verify_password, hash_password, refresh_token_check, \
    create_access_token, \
    create_refresh_token
from src.exceptions.rights_errors import refresh_token_expire_error
from src.exceptions.valid_errors import user_not_found, invalid_password, token_not_found, invalid_email_or_password
from src.repositories.user_repository import UserRepository
from src.repositories.token_repository import TokenRepository
from src.schemas.user import UserData, PassChange


class AccountService:
    def __init__(self, user_repo: UserRepository, token_repo: TokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def get_user_profile(self, user_id: int) -> User:
        result = await self.user_repo.get_user_repo(user_id=user_id)
        if result is None:
            user_not_found()
        return result

    async def update_user_data(self, user_id: int, data: UserData) -> None:
        await self.user_repo.upd_user_data_repo(user_id=user_id, data=data)
        await self.user_repo.commit()

    async def upd_user_pass(self, user: User, data: PassChange) -> None:
        if not verify_password(data.current_password, user.password):
            invalid_password()
        hashed_pass = hash_password(data.new_password)
        await self.user_repo.update_pass_repo(user_id=user.id, password=hashed_pass)
        await self.token_repo.delete_tokens_repo(user_id=user.id)
        await self.user_repo.commit()

    async def deactivate_user(self, user_id: int) -> None:
        await self.user_repo.deactivate_user_repo(user_id=user_id)
        await self.token_repo.delete_tokens_repo(user_id=user_id)
        await self.user_repo.commit()

    async def restore_user(self, data: AuthData) -> dict:
        user = await self.user_repo.get_user_repo(email=data.email)
        if user is None or not verify_password(data.password, user.password):
            invalid_email_or_password()
        await self.user_repo.restore_user_repo(user_id=user.user_id)
        access_token = create_access_token({"sub": str(user.id)})
        refresh_token = create_refresh_token({"sub": str(user.id)})
        await self.token_repo.create_token_repo(TokenData(
            user_id=user.id,
            token=refresh_token,
            expire=datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS),
            created=datetime.now()
        ))
        await self.user_repo.commit()
        return {"user_id": user.id, "access_token": access_token, "refresh_token": refresh_token}

    async def refresh_user_token(self, refresh_token: str) -> dict:
        if not refresh_token:
            refresh_token_expire_error()
        user_id = refresh_token_check(refresh_token)
        if await self.token_repo.delete_tokens_repo(user_id=user_id, token=refresh_token):
            token_not_found()
        access_token = create_access_token({"sub": str(user_id)})
        refresh_token = create_refresh_token({"sub": str(user_id)})
        await self.token_repo.create_token_repo(TokenData(
            user_id=user_id,
            token=refresh_token,
            expire=datetime.now() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS),
            created=datetime.now()))
        await self.token_repo.commit()
        return {"user_id": user_id, "access_token": access_token, "refresh_token": refresh_token}
