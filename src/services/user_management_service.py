from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from src.exceptions.system_errors import internal_server_error
from src.core.security import hash_password
from src.exceptions.validation_errors import invalid_email, user_already_exists
from src.exceptions.conflict_errors import account_can_be_restored
from src.exceptions.resource_errors import user_not_found, users_not_found
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.schemas.user import RegUserData, FullUserData, ChangeUserRole
from src.utils.validators import is_valid_email


class UserManagementService:
    def __init__(self, user_repo: UserRepository, token_repo: TokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def create_user(self, data: RegUserData) -> dict:
        try:
            if not is_valid_email(email=data.email):
                invalid_email()
            is_active = await self.user_repo.get_user_status_repo(email=data.email)
            if is_active is not None:
                if not is_active:
                    account_can_be_restored(email=data.email)
                user_already_exists(email=data.email)
            hashed_password = hash_password(data.password)
            result = await self.user_repo.create_user_repo(data=data, hashed_password=hashed_password)
            await self.user_repo.commit()
            return {"user_id": result}
        except IntegrityError:
            await self.user_repo.rollback()
            user_already_exists(email=data.email)
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def get_user(self, user_id: int) -> dict:
        try:
            result = await self.user_repo.get_user_repo(user_id=user_id)
            if result is None:
                user_not_found()
            return {"user": FullUserData.model_validate(result)}
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def get_users(self) -> dict:
        try:
            results = await self.user_repo.get_all_users_repo()
            if not results:
                users_not_found()
            return {"users": [FullUserData.model_validate(user) for user in results]}
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def change_user_role(self, data: ChangeUserRole) -> None:
        try:
            if await self.user_repo.get_user_repo(user_id=data.id) is None:
                user_not_found()
            await self.user_repo.change_user_role_repo(data=data)
            await self.user_repo.commit()
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def restore_user(self, user_id: int) -> None:
        try:
            if await self.user_repo.get_user_repo(user_id=user_id) is None:
                user_not_found()
            await self.user_repo.restore_user_repo(user_id=user_id)
            await self.user_repo.commit()
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def restore_all_users(self) -> None:
        try:
            await self.user_repo.restore_all_users_repo()
            await self.user_repo.commit()
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def deactivate_user(self, user_id: int) -> None:
        try:
            if await self.user_repo.get_user_repo(user_id=user_id) is None:
                user_not_found()
            await self.user_repo.deactivate_user_repo(user_id)
            await self.token_repo.delete_tokens_repo(user_id=user_id)
            await self.user_repo.commit()
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def deactivate_all_users(self) -> None:
        try:
            await self.user_repo.deactivate_all_users_repo()
            await self.token_repo.delete_all_tokens_repo()
            await self.user_repo.commit()
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)
