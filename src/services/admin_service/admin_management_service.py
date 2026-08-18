from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from src.exceptions.system_errors import internal_server_error
from src.exceptions.resource_errors import users_not_found
from src.schemas.user import FullUserData
from src.exceptions.validation_errors import invalid_email, user_already_exists
from src.exceptions.conflict_errors import account_can_be_restored
from src.exceptions.resource_errors import user_not_found
from src.core.security import hash_password
from src.repositories.user_repository import UserRepository
from src.schemas.admin import RegAdminData
from src.utils.validators import is_valid_email


class AdminManagementService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def create_admin(self, data: RegAdminData) -> None:
        try:
            if not is_valid_email(email=data.email):
                invalid_email()
            is_active = await self.user_repo.get_user_repo(email=data.email)
            if is_active is not None:
                if not is_active:
                    account_can_be_restored(email=data.email)
                user_already_exists(email=data.email)
            hashed_password = hash_password(data.password)
            await self.user_repo.create_admin_repo(data=data, hashed_password=hashed_password)
            await self.user_repo.commit()
        except IntegrityError:
            await self.user_repo.rollback()
            user_already_exists(email=data.email)
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def make_admin(self, user_id: int) -> None:
        try:
            if await self.user_repo.get_user_repo(user_id=user_id) is None:
                user_not_found()
            await self.user_repo.make_admin_repo(user_id)
            await self.user_repo.commit()
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def get_all_admins(self) -> dict:
        try:
            results = await self.user_repo.get_all_admins_repo()
            if not results:
                users_not_found()
            return {"admins": [FullUserData.model_validate(admin)
                               for admin in results]}
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)

    async def remove_admin(self, user_id: int) -> None:
        try:
            if await self.user_repo.get_user_repo(user_id=user_id) is None:
                user_not_found()
            await self.user_repo.remove_admin(user_id)
            await self.user_repo.commit()
        except SQLAlchemyError as e:
            await self.user_repo.rollback()
            internal_server_error(e)
