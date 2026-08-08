from datetime import datetime, timedelta
from sqlalchemy.exc import IntegrityError

from core.api_config import ACCESS_TOKEN_EXPIRE_MINUTES
from exceptions.api_errors import unexpected_error
from exceptions.rights_errors import user_blocked, refresh_token_expire_error
from exceptions.valid_errors import user_already_exists, invalid_email, invalid_email_or_password
from repositories.token_repository import TokenRepository
from repositories.user_repository import UserRepository
from schemas.ref_token import RefToken
from schemas.user import RegUserData, AuthData
from utils.tokens import build_access_token, build_refresh_token
from utils.validators import is_valid_email
from core.security import hash_password, create_access_token, create_refresh_token, access_token_check, verify_password


class AuthService:
    def __init__(self, user_repo: UserRepository, token_repo: TokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def register_user(self, user_data: RegUserData) -> dict:
        try:
            if not is_valid_email(email=user_data.email):
                invalid_email()

            email_is_exists = await self.user_repo.email_exists(email=user_data.email)
            if email_is_exists:
                user_already_exists(email=user_data.email)

            hashed_password = hash_password(password=user_data.password)
            user_id = await self.user_repo.register_user(user_data=user_data, hashed_password=hashed_password)
            access_token = create_access_token(build_access_token({"sub": user_id}))
            refresh_token = create_refresh_token(build_refresh_token({"sub": user_id}))
            await self.token_repo.create_ref_token(RefToken(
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
        except Exception as e:
            unexpected_error(e)

    async def login_user(self, auth_data: AuthData) -> dict:
        try:
            user = await self.user_repo.get_user_by_email(email=auth_data.email)
            if user is None or not verify_password(auth_data.password, user.password):
                invalid_email_or_password()
            if not user.is_active:
                user_blocked(user.id)
            await self.token_repo.delete_all_user_tokens(user.id)
            access_token = create_access_token(build_access_token({"sub": user.id}))
            refresh_token = create_refresh_token(build_refresh_token({"sub": user.id}))
            await self.token_repo.create_ref_token(RefToken(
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
        except Exception as e:
            unexpected_error(e)

    async def logout_user(self, access_token: str) -> dict:
        if not access_token:
            refresh_token_expire_error()
        user_id = access_token_check(access_token)
        await self.token_repo.delete_all_user_tokens(user_id)
        await self.token_repo.commit()
        return {"user_id": user_id}
