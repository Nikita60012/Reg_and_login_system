from datetime import datetime, timedelta, timezone
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from src.exceptions.system_errors import internal_server_error
from src.core.api_config import REFRESH_TOKEN_EXPIRE_DAYS
from src.exceptions.conflict_errors import account_can_be_restored
from src.exceptions.resource_errors import user_not_found, token_not_found
from src.exceptions.auth_errors import refresh_token_expire_error
from src.exceptions.permission_errors import user_blocked
from src.exceptions.validation_errors import user_already_exists, invalid_email
from src.exceptions.auth_errors import invalid_email_or_password
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.schemas.token import TokenData
from src.schemas.user import RegUserData, AuthData
from src.utils.validators import is_valid_email
from src.core.security import hash_password, create_access_token, create_refresh_token, access_token_check, \
    verify_password


class AuthService:
    def __init__(self, user_repo: UserRepository, token_repo: TokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def register_user(self, data: RegUserData) -> dict:
        try:
            if not is_valid_email(email=data.email):
                invalid_email()
            is_active = await self.user_repo.get_user_status_repo(email=data.email)
            if is_active is not None:
                if not is_active:
                    account_can_be_restored(email=data.email)
                user_already_exists(email=data.email)
            hashed_password = hash_password(password=data.password)
            user_id = await self.user_repo.create_user_repo(data=data, hashed_password=hashed_password)
            access_token = create_access_token({"sub": str(user_id)})
            refresh_token = create_refresh_token({"sub": str(user_id)})
            await self.token_repo.create_token_repo(TokenData(
                user_id=user_id,
                token=refresh_token,
                expire=datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS),
                created=datetime.now(timezone.utc)
            ))
            await self.user_repo.commit()
            return {
                "user_id": user_id,
                "access_token": access_token,
                "refresh_token": refresh_token
            }
        except IntegrityError:
            await self.user_repo.rollback()
            user_already_exists(email=data.email)
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def login_user(self, data: AuthData) -> dict:
        try:
            user = await self.user_repo.get_user_repo(email=data.email)
            if user is None or not verify_password(data.password, user.password):
                invalid_email_or_password()
            if not user.is_active:
                user_blocked(user.id)
            await self.token_repo.delete_all_user_expired_tokens_repo(user.id)
            access_token = create_access_token({"sub": str(user.id)})
            refresh_token = create_refresh_token({"sub": str(user.id)})
            await self.token_repo.create_token_repo(TokenData(
                user_id=user.id,
                token=refresh_token,
                expire=datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS),
                created=datetime.now(timezone.utc)
            ))
            await self.token_repo.commit()
            return {
                "user_id": user.id,
                "access_token": access_token,
                "refresh_token": refresh_token
            }
        except SQLAlchemyError as e:
            await self.token_repo.rollback()
            internal_server_error(e)

    async def logout_user(self, access_token: str) -> dict:
        try:
            if not access_token:
                refresh_token_expire_error()
            user_id = access_token_check(access_token)
            if await self.user_repo.get_user_repo(user_id) is None:
                user_not_found()
            if await self.token_repo.delete_tokens_repo(user_id=user_id, token=access_token):
                token_not_found()
            await self.token_repo.commit()
            return {"user_id": user_id}
        except SQLAlchemyError as e:
            await self.token_repo.rollback()
            internal_server_error(e)
