from src.core.security import hash_password
from src.exceptions.valid_errors import invalid_email, user_already_exists, users_not_found, user_not_found, \
    account_can_be_restored
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.schemas.user import RegUserData, FullUserData, ChangeUserRole
from src.utils.validators import is_valid_email


class UserManagementService:
    def __init__(self, user_repo: UserRepository, token_repo: TokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def create_user(self, data: RegUserData) -> dict:
        if not is_valid_email(email=data.email):
            invalid_email()
        is_active = await self.user_repo.email_exists_repo(email=data.email)
        if is_active is not None:
            if not is_active:
                account_can_be_restored(email=data.email)
            user_already_exists(email=data.email)
        hashed_password = hash_password(data.password)
        result = await self.user_repo.create_user_repo(data=data, hashed_password=hashed_password)
        await self.user_repo.commit()
        return {"user_id": result}

    async def get_user(self, user_id: int) -> dict:
        result = await self.user_repo.get_user_repo(user_id=user_id)
        if result is None:
            user_not_found()
        return {"user": FullUserData.model_validate(result).model_dump()}

    async def get_users(self) -> dict:
        results = await self.user_repo.get_all_users_repo()
        if not results:
            users_not_found()
        return {"users": [FullUserData.model_validate(user).model_dump() for user in results]}

    async def change_user_role(self, data: ChangeUserRole) -> None:
        if await self.user_repo.get_user_repo(user_id=data.id) is None:
            user_not_found()
        await self.user_repo.change_user_role_repo(data=data)
        await self.user_repo.commit()

    async def restore_user(self, user_id: int) -> None:
        if await self.user_repo.get_user_repo(user_id=user_id) is None:
            user_not_found()
        await self.user_repo.restore_user_repo(user_id=user_id)
        await self.user_repo.commit()

    async def restore_all_users(self) -> None:
        await self.user_repo.restore_all_users_repo()
        await self.user_repo.commit()

    async def deactivate_user(self, user_id: int) -> None:
        if await self.user_repo.get_user_repo(user_id=user_id) is None:
            user_not_found()
        await self.user_repo.deactivate_user_repo(user_id)
        await self.token_repo.delete_tokens_repo(user_id=user_id)
        await self.user_repo.commit()

    async def deactivate_all_users(self) -> None:
        await self.user_repo.deactivate_all_users_repo()
        await self.token_repo.delete_all_tokens_repo()
        await self.user_repo.commit()
