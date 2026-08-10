import logging
from datetime import datetime, timedelta
from sqlalchemy.exc import IntegrityError

from exceptions.valid_errors import user_not_found, token_not_found
from src.core.api_config import ACCESS_TOKEN_EXPIRE_MINUTES
from src.exceptions.api_errors import unexpected_error
from src.exceptions.rights_errors import user_blocked, refresh_token_expire_error
from src.exceptions.valid_errors import user_already_exists, invalid_email, invalid_email_or_password
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.schemas.token import RefToken
from src.schemas.user import RegUserData, AuthData
from src.utils.validators import is_valid_email
from src.core.security import hash_password, create_access_token, create_refresh_token, access_token_check, \
    verify_password


class AuthService:
    def __init__(self, user_repo: UserRepository, token_repo: TokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def register_user(self, user_data: RegUserData) -> dict:
        try:
            if not is_valid_email(email=user_data.email):
                invalid_email()
            if await self.user_repo.email_exists_repo(email=user_data.email) is not None:
                user_already_exists(email=user_data.email)
            # TODO если пользователь удалял аккаунт - восстановить его
            user_data.password = hash_password(password=user_data.password)
            user_id = await self.user_repo.create_user_repo(user_data=user_data)
            access_token = create_access_token({"sub": str(user_id)})
            refresh_token = create_refresh_token({"sub": str(user_id)})
            await self.token_repo.create_token_repo(RefToken(
                user_id=user_id,
                token=refresh_token,
                expire=datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
                created=datetime.now()
            ))
            await self.user_repo.commit()
            return {
                "user_id": user_id,
                "access_token": access_token,
                "refresh_token": refresh_token
            }
        except IntegrityError:
            await self.user_repo.rollback()
            user_already_exists(email=user_data.email)

    async def restore_user(self, user_data: RegUserData):
        pass

    async def login_user(self, auth_data: AuthData) -> dict:
        user = await self.user_repo.get_user_by_email_repo(email=auth_data.email)
        if user is None or not verify_password(auth_data.password, user.password):
            invalid_email_or_password()
        if not user.is_active:
            user_blocked(user.id)
        await self.token_repo.delete_all_user_tokens_repo(user.id)
        access_token = create_access_token({"sub": str(user.id)})
        refresh_token = create_refresh_token({"sub": str(user.id)})
        await self.token_repo.create_token_repo(RefToken(
            user_id=user.id,
            token=refresh_token,
            expire=datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
            created=datetime.now()
        ))
        await self.token_repo.commit()
        return {
            "user_id": user.id,
            "access_token": access_token,
            "refresh_token": refresh_token
        }

    async def logout_user(self, access_token: str) -> dict:
        if not access_token:
            refresh_token_expire_error()
        user_id = access_token_check(access_token)
        if await self.user_repo.get_user_by_id_repo(user_id) is None:
            user_not_found()
        if await self.token_repo.delete_user_token_repo(user_id, access_token):
            token_not_found()
        await self.token_repo.commit()
        return {"user_id": user_id}
