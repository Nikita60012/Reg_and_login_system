from dataclasses import asdict
from pygments.lexers import data

from exceptions.valid_errors import token_not_found, user_not_found, tokens_not_found, invalid_email, \
    user_already_exists, users_not_found
from schemas.token import TokenInfo
from schemas.user import RegUserData
from src.core.security import access_token_check, hash_password, verify_admin
from src.repositories.admin_repository import AdminRepository
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.schemas.admin import RegAdminData
from src.schemas.user import UserInfo
from utils.validators import is_valid_email


class AdminService:
    def __init__(self, admin_repo: AdminRepository, token_repo: TokenRepository, user_repo: UserRepository):
        self.admin_repo = admin_repo
        self.token_repo = token_repo
        self.user_repo = user_repo

    async def create_admin(self, data: RegAdminData, token: str) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        if not is_valid_email(email=data.email):
            invalid_email()
        if await self.user_repo.email_exists_repo(email=data.email):
            user_already_exists(email=data.email)
        hashed_password = hash_password(data.password)
        await self.admin_repo.create_admin_repo(data=data, hashed_password=hashed_password)
        await self.admin_repo.commit()
        return {"admin_id": admin_id}

    async def make_admin(self, token: str, user_id: int) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        if await self.user_repo.get_user_by_id_repo(user_id=user_id) is None:
            user_not_found()
        await self.admin_repo.make_admin_repo(user_id)
        await self.admin_repo.commit()
        return {"admin_id": admin_id}

    async def remove_admin(self, token: str, user_id: int) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        if await self.user_repo.get_user_by_id_repo(user_id=user_id) is None:
            user_not_found()
        await self.admin_repo.remove_admin(user_id)
        await self.admin_repo.commit()
        return {"admin_id": admin_id}

    async def create_user(self, token: str, data: RegUserData) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        if not is_valid_email(email=data.email):
            invalid_email()
        if await self.user_repo.email_exists_repo(email=data.email):
            user_already_exists(email=data.email)
        hashed_password = hash_password(data.password)
        result = await self.user_repo.create_user_repo(user_data=data, hashed_password=hashed_password)
        await self.user_repo.commit()
        return {"admin_id": admin_id, "user_id": result}

    async def get_users(self, token: str) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        users = await self.admin_repo.get_users_repo()
        if not users:
            users_not_found()
        return {"admin_id": admin_id,
                "users": [asdict(user) for user in users]}

    async def get_user(self, token: str, user_id: int) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        result = await self.user_repo.get_user_by_id_repo(user_id)
        user = UserInfo(id=result.id, name=result.name,
                        surname=result.surname, patronym=result.patronym,
                        email=result.email, is_active=result.is_active,
                        is_superuser=result.is_superuser)
        return {"admin_id": admin_id,
                "user_data": asdict(user)}

    async def deactivate_user(self, token, user_id: int) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        if await self.user_repo.get_user_by_id_repo(user_id=user_id) is None:
            user_not_found()
        await self.user_repo.deactivate_user_repo(user_id)
        await self.user_repo.commit()
        return {"user_id": user_id}

    async def get_tokens(self, token: str) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        tokens = await self.token_repo.get_tokens_repo()
        if not tokens:
            tokens_not_found()
        return {"admin_id": admin_id,
                "tokens": [asdict(token) for token in tokens]}

    async def get_token(self, token: str, token_id: int) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        result = await self.token_repo.get_token_by_id_repo(token_id)
        if result is None:
            token_not_found()
        token = TokenInfo(id=result.id, user_id=result.user_id,
                          token=result.token, expire=result.expire,
                          created=result.created)
        return {"admin_id": admin_id,
                "token": token}

    async def delete_token(self, token, token_id: int) -> dict:
        admin_id = access_token_check(token)
        admin = await self.user_repo.get_user_by_id_repo(user_id=admin_id)
        if admin is None:
            user_not_found()
        verify_admin(admin)
        if await self.token_repo.delete_token_by_id_repo(token_id):
            token_not_found()
        await self.token_repo.commit()
        return {"admin_id": admin_id}

    async def grant_access(self):
        # TODO
        pass

    async def revoke_access(self):
        # TODO
        pass
