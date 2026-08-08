from datetime import datetime, timedelta

from core.api_config import REFRESH_TOKEN_EXPIRE_DAYS
from core.security import access_token_check, verify_password, hash_password, refresh_token_check, create_access_token, \
    create_refresh_token
from exceptions.api_errors import unexpected_error
from exceptions.rights_errors import refresh_token_expire_error, access_token_expire_error
from exceptions.valid_errors import user_not_found, invalid_password, token_not_found
from models import User, Token
from repositories.user_repository import UserRepository
from repositories.token_repository import TokenRepository
from schemas.user import UserData, PassChange
from utils.tokens import build_access_token


class UserService:
    def __init__(self, user_repo: UserRepository, token_repo: TokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def get_user(self, access_token: str) -> UserData:
        try:
            if not access_token:
                refresh_token_expire_error()
            user_id = access_token_check(access_token)
            user = await self.user_repo.get_user_by_id(user_id=user_id)
            if user is None:
                user_not_found()
            return UserData(
                name=user.name,
                surname=user.surname,
                email=user.email,
                patronym=user.patronym
            )
        except Exception as e:
            unexpected_error(e)

    async def update_user_data(self, access_token: str, data: UserData) -> None:
        try:
            if not access_token:
                access_token_expire_error()
            user_id = access_token_check(access_token)
            await self.user_repo.upd_user_data(user_id=user_id, user_data=data)
            await self.user_repo.commit()
        except Exception as e:
            unexpected_error(e)

    async def upd_user_pass(self, access_token: str, data: PassChange) -> None:
        try:
            if not access_token:
                access_token_expire_error()
            user_id = access_token_check(access_token)
            current_pass = await self.user_repo.get_user_pass(user_id=user_id)
            if not verify_password(data.current_password, current_pass):
                invalid_password()
            hashed_pass = hash_password(data.new_password)
            await self.user_repo.upd_pass(user_id=user_id, password=hashed_pass)
        except Exception as e:
            unexpected_error(e)

    async def del_user(self, access_token: str) -> int:
        try:
            if not access_token:
                access_token_expire_error()
            user_id = access_token_check(access_token)
            if await self.user_repo.delete_user(user_id=user_id):
                user_not_found()
            await self.user_repo.commit()
            return user_id
        except Exception as e:
            unexpected_error(e)

    async def refresh_user_token(self, refresh_token: str) -> list:
        try:
            if not refresh_token:
                refresh_token_expire_error()
            user_id = refresh_token_check(refresh_token)
            result = await self.token_repo.get_ref_token(token=refresh_token)
            if result is None:
                token_not_found()
            if await self.token_repo.del_user_token(user_id=user_id, token=refresh_token):
                token_not_found()
            access_token = create_access_token(build_access_token({"sub": user_id}))
            refresh_token = create_refresh_token(build_access_token({"sub": user_id}))
            await self.token_repo.create_ref_token(Token(user_id=user_id, token=refresh_token,
                                                         expire=datetime.now() + timedelta(
                                                             days=REFRESH_TOKEN_EXPIRE_DAYS),
                                                         created=datetime.now()))
            await self.token_repo.session.commit()
            return [user_id, access_token, refresh_token]
        except Exception as e:
            unexpected_error(e)
