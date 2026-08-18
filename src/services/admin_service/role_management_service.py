from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from src.exceptions.system_errors import internal_server_error
from src.exceptions.resource_errors import resource_not_found, resources_not_found
from src.exceptions.validation_errors import role_already_exists
from src.schemas.role import RoleData, FullRoleData
from src.repositories.role_repository import RoleRepository


class RoleManagementService:
    def __init__(self, role_repo: RoleRepository):
        self.role_repo = role_repo

    async def create_role(self, data: RoleData) -> None:
        try:
            if await self.role_repo.get_role_repo(name=data.name) is not None:
                role_already_exists(name=data.name)
            await self.role_repo.create_role_repo(role=data)
            await self.role_repo.commit()
        except IntegrityError:
            await self.role_repo.rollback()
            role_already_exists(name=data.name)
        except SQLAlchemyError as e:
            await self.role_repo.rollback()
            internal_server_error(e)

    async def get_role(self, role_id: int) -> dict:
        try:
            result = await self.role_repo.get_role_repo(role_id=role_id)
            if result is None:
                resource_not_found("Role", role_id)
            return {"role": FullRoleData.model_validate(result)}
        except SQLAlchemyError as e:
            await self.role_repo.rollback()
            internal_server_error(e)

    async def get_all_roles(self) -> dict:
        try:
            results = await self.role_repo.get_all_roles_repo()
            if not results:
                resources_not_found("Roles")
            return {"roles": [FullRoleData.model_validate(role)
                              for role in results]}
        except SQLAlchemyError as e:
            await self.role_repo.rollback()
            internal_server_error(e)

    async def update_role(self, role_id: int, data: RoleData) -> None:
        try:
            if await self.role_repo.get_role_repo(role_id=role_id) is None:
                resource_not_found("Role", role_id)
            await self.role_repo.update_role_repo(role_id=role_id, role=data)
            await self.role_repo.commit()
        except SQLAlchemyError as e:
            await self.role_repo.rollback()
            internal_server_error(e)

    async def delete_role(self, role_id: int) -> None:
        try:
            if await self.role_repo.delete_role_repo(role_id):
                resource_not_found("Role", role_id)
            await self.role_repo.commit()
        except SQLAlchemyError as e:
            await self.role_repo.rollback()
            internal_server_error(e)

    async def delete_roles(self, role_ids: list[int]) -> None:
        try:
            if await self.role_repo.delete_roles_repo(role_ids):
                resources_not_found("Roles")
            await self.role_repo.commit()
        except SQLAlchemyError as e:
            await self.role_repo.rollback()
            internal_server_error(e)

    async def delete_all_roles(self) -> None:
        try:
            if await self.role_repo.delete_all_roles_repo():
                resources_not_found("Roles")
            await self.role_repo.commit()
        except SQLAlchemyError as e:
            await self.role_repo.rollback()
            internal_server_error(e)
