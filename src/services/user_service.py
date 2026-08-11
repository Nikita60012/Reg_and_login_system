from datetime import datetime, timedelta

from src.core.api_config import REFRESH_TOKEN_EXPIRE_DAYS
from src.core.security import access_token_check, verify_password, hash_password, refresh_token_check, \
    create_access_token, \
    create_refresh_token
from src.exceptions.rights_errors import refresh_token_expire_error, access_token_expire_error
from src.exceptions.valid_errors import user_not_found, invalid_password, token_not_found
from src.models import Token
from src.repositories.user_repository import UserRepository
from src.repositories.token_repository import TokenRepository
from src.schemas.user import UserData, PassChange


class UserService:
    def __init__(self, user_repo: UserRepository, token_repo: TokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def get_user(self, access_token: str) -> UserData:
        if not access_token:
            access_token_expire_error()
        user_id = access_token_check(access_token)
        user = await self.user_repo.get_user_by_id_repo(user_id=user_id)
        if user is None:
            user_not_found()
        user_data = UserData(
            name=user.name,
            surname=user.surname,
            email=user.email,
            patronym=user.patronym
        )
        return user_data

    async def update_user_data(self, access_token: str, data: UserData) -> None:
        if not access_token:
            access_token_expire_error()
        user_id = access_token_check(access_token)
        if await self.user_repo.get_user_by_id_repo(user_id=user_id) is None:
            user_not_found()
        await self.user_repo.upd_user_data_repo(user_id=user_id, user_data=data)
        await self.user_repo.commit()

    async def upd_user_pass(self, access_token: str, data: PassChange) -> None:
        if not access_token:
            access_token_expire_error()
        user_id = access_token_check(access_token)
        current_pass = await self.user_repo.get_user_pass_repo(user_id=user_id)
        if current_pass is None:
            user_not_found()
        if not verify_password(data.current_password, current_pass):
            invalid_password()
        hashed_pass = hash_password(data.new_password)
        await self.user_repo.update_pass_repo(user_id=user_id, password=hashed_pass)
        await self.user_repo.commit()
        await self.token_repo.delete_all_user_token_repo(user_id=user_id, token=access_token)

    async def deactivate_user(self, access_token: str) -> int:
        if not access_token:
            access_token_expire_error()
        user_id = access_token_check(access_token)
        if await self.user_repo.get_user_by_id_repo(user_id=user_id) is None:
            user_not_found()
        await self.user_repo.deactivate_user_repo(user_id=user_id)
        await self.user_repo.commit()
        return user_id

    async def refresh_user_token(self, refresh_token: str) -> list:
        if not refresh_token:
            refresh_token_expire_error()
        user_id = refresh_token_check(refresh_token)
        if await self.token_repo.delete_user_current_token_repo(user_id=user_id, token=refresh_token):
            token_not_found()
        access_token = create_access_token({"sub": str(user_id)})
        refresh_token = create_refresh_token({"sub": str(user_id)})
        await self.token_repo.create_token_repo(Token(user_id=user_id, token=refresh_token,
                                                      expire=datetime.now() + timedelta(
                                                          days=REFRESH_TOKEN_EXPIRE_DAYS),
                                                      created=datetime.now()))
        await self.token_repo.commit()
        return [user_id, access_token, refresh_token]
