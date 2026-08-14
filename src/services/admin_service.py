from exceptions.valid_errors import users_not_found, some_permissions_not_found, one_permission_not_found, \
    some_roles_not_found
from schemas.user import FullUserData
from src.exceptions.valid_errors import token_not_found, user_not_found, tokens_not_found, invalid_email, \
    user_already_exists, role_not_found, permission_not_found, permissions_not_found, roles_not_found, \
    role_or_permission_not_found, role_or_permissions_not_found, roles_or_permission_not_found, \
    roles_or_permissions_not_found, permission_already_exists, account_can_be_restored, role_already_exists
from src.repositories.permission_repository import PermissionRepository
from src.repositories.role_permissions_repository import RolePermissionsRepository
from src.schemas.permission import PermissionData, FullPermissionData
from src.schemas.role import RoleData, FullRoleData
from src.schemas.role_permissions import RolePermissionData, RolePermissionsData, RolesPermissionData
from src.schemas.token import FullTokenData
from src.core.security import hash_password
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.repositories.role_repository import RoleRepository
from src.schemas.admin import RegAdminData
from src.utils.validators import is_valid_email


class AdminService:
    def __init__(self, token_repo: TokenRepository, user_repo: UserRepository,
                 role_repo: RoleRepository, permission_repo: PermissionRepository,
                 role_permissions_repo: RolePermissionsRepository):
        self.token_repo = token_repo
        self.user_repo = user_repo
        self.role_repo = role_repo
        self.permission_repo = permission_repo
        self.role_permissions_repo = role_permissions_repo

    # Admins
    async def create_admin(self, data: RegAdminData) -> None:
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

    async def make_admin(self, user_id: int) -> None:
        if await self.user_repo.get_user_repo(user_id=user_id) is None:
            user_not_found()
        await self.user_repo.make_admin_repo(user_id)
        await self.user_repo.commit()

    async def get_all_admins(self) -> dict:
        results = await self.user_repo.get_all_admins_repo()
        if not results:
            users_not_found()
        return {"admins": [FullUserData.model_validate(admin).model_dump()
                           for admin in results]}

    async def remove_admin(self, user_id: int) -> None:
        if await self.user_repo.get_user_repo(user_id=user_id) is None:
            user_not_found()
        await self.user_repo.remove_admin(user_id)
        await self.user_repo.commit()

    # Tokens
    async def get_token(self, token_id: int) -> dict:
        result = await self.token_repo.get_token(token_id=token_id)
        if result is None:
            token_not_found()
        return {"token": FullTokenData.model_validate(result).model_dump()}

    async def get_all_tokens(self) -> dict:
        tokens = await self.token_repo.get_all_tokens_repo()
        if not tokens:
            tokens_not_found()
        return {"tokens": [FullTokenData.model_validate(token).model_dump()
                           for token in tokens]}

    async def delete_token(self, token_id: int) -> None:
        if await self.token_repo.delete_tokens_repo(token_id=token_id):
            token_not_found()
        await self.token_repo.commit()

    async def delete_tokens(self, token_ids: list[int]) -> None:
        if await self.token_repo.delete_tokens_by_ids_repo(token_ids):
            tokens_not_found()
        await self.token_repo.commit()

    async def delete_all_tokens(self) -> None:
        if await self.token_repo.delete_all_tokens_repo():
            tokens_not_found()
        await self.token_repo.commit()

    # Roles
    async def create_role(self, data: RoleData) -> None:
        if await self.role_repo.get_role_repo(name=data.name) is not None:
            role_already_exists()
        await self.role_repo.create_role_repo(role=data)
        await self.role_repo.commit()

    async def get_role(self, role_id: int) -> dict:
        result = await self.role_repo.get_role_repo(role_id=role_id)
        if result is None:
            role_not_found()
        return {"role": FullRoleData.model_validate(result).model_dump()}

    async def get_all_roles(self) -> dict:
        results = await self.role_repo.get_all_roles_repo()
        if not results:
            roles_not_found()
        return {"roles": [FullRoleData.model_validate(role).model_dump()
                          for role in results]}

    async def update_role(self, role_id: int, data: RoleData) -> None:
        if await self.role_repo.get_role_repo(role_id=role_id) is None:
            role_not_found()
        await self.role_repo.update_role_repo(role_id=role_id, role=data)
        await self.role_repo.commit()

    async def delete_role(self, role_id: int) -> None:
        if await self.role_repo.delete_role_repo(role_id):
            role_not_found()
        await self.role_repo.commit()

    async def delete_roles(self, role_ids: list[int]) -> None:
        if await self.role_repo.delete_roles_repo(role_ids):
            roles_not_found()
        await self.role_repo.commit()

    async def delete_all_roles(self) -> None:
        if await self.role_repo.delete_all_roles_repo():
            roles_not_found()
        await self.role_repo.commit()

    # Permissions
    async def create_permission(self, data: PermissionData) -> None:
        if await self.permission_repo.get_permission_repo(name=data.name) is not None:
            permission_already_exists()
        await self.permission_repo.create_permission_repo(data=data)
        await self.permission_repo.commit()

    async def get_permission(self, perm_id: int) -> dict:
        result = await self.permission_repo.get_permission_repo(perm_id)
        if result is None:
            permission_not_found()
        return {"permission": FullPermissionData.model_validate(result).model_dump()}

    async def get_all_permissions(self) -> dict:
        results = await self.permission_repo.get_all_permissions_repo()
        if not results:
            permissions_not_found()
        return {"permissions": [FullPermissionData.model_validate(permission).model_dump()
                                for permission in results]}

    async def update_permission(self, perm_id: int, data: PermissionData) -> None:
        if await self.permission_repo.get_permission_repo(perm_id=perm_id) is None:
            permission_not_found()
        await self.permission_repo.update_permission_repo(perm_id=perm_id, data=data)
        await self.permission_repo.commit()

    async def delete_permission(self, user_id: int) -> None:
        if await self.permission_repo.delete_permission_repo(user_id):
            permission_not_found()
        await self.permission_repo.commit()

    async def delete_permissions(self, permissions_ids: list[int]) -> None:
        if await self.permission_repo.delete_permissions_repo(perm_ids=permissions_ids):
            permissions_not_found()
        await self.permission_repo.commit()

    async def delete_all_permissions(self) -> None:
        if await self.permission_repo.delete_all_permissions_repo():
            permissions_not_found()
        await self.permission_repo.commit()

    # Role_Permissions
    async def connect_role_permission(self, data: RolePermissionData) -> None:
        if await self.role_repo.get_role_repo(role_id=data.role_id) is None:
            role_not_found()
        if await self.permission_repo.get_permission_repo(perm_id=data.perm_id) is None:
            permission_not_found()
        await self.role_permissions_repo.connect_role_permission_repo(data)
        await self.role_permissions_repo.commit()

    async def connect_role_permissions(self, data: RolePermissionsData) -> None:
        if await self.role_repo.get_role_repo(role_id=data.role_id) is None:
            role_not_found()
        result = await self.permission_repo.check_permissions_exist(perm_ids=data.permission_ids)
        if not result["exists"]:
            permissions_not_found()
        elif len(result["missing"]) > 1:
            some_permissions_not_found(result["missing"])
        elif len(result["missing"]) == 1:
            one_permission_not_found(result["missing"][0])
        await self.role_permissions_repo.connect_role_permissions_repo(data)
        await self.role_permissions_repo.commit()

    async def connect_roles_permission(self, data: RolesPermissionData) -> None:
        result = await self.role_repo.check_role_exists(role_ids=data.role_ids)
        if not result["exists"]:
            roles_not_found()
        elif len(result["missing"]) > 1:
            some_roles_not_found(result["missing"])
        elif len(result["missing"]) == 1:
            one_permission_not_found(result["missing"][0])
        if await self.permission_repo.get_permission_repo(perm_id=data.perm_id) is None:
            permission_not_found()
        await self.role_permissions_repo.connect_roles_permission_repo(data)
        await self.role_permissions_repo.commit()

    async def get_role_permissions(self, role_id: int) -> dict:
        if await self.role_repo.get_role_repo(role_id=role_id) is None:
            role_not_found()
        results = await self.role_permissions_repo.get_role_permissions_repo(role_id)
        if not results:
            permissions_not_found()
        return {"role_id": role_id,
                "permissions": [role_permission.permission_id
                                for role_permission in results]}

    async def get_roles_permission(self, permission_id: int) -> dict:
        if await self.permission_repo.get_permission_repo(perm_id=permission_id) is None:
            permission_not_found()
        roles_permission = await self.role_permissions_repo.get_roles_permission_repo(permission_id)
        if not roles_permission:
            roles_not_found()
        return {"role_id": [role_permission.role_id for role_permission in roles_permission],
                "permissions": permission_id}

    async def get_all_roles_permissions(self) -> dict:
        roles_permissions = await self.role_permissions_repo.get_all_role_permission_repo()
        if not roles_permissions:
            roles_or_permissions_not_found()
        return {"roles_permissions": [{"role_id": role_permission.role_id,
                                       "permission_id": role_permission.permission_id}
                                      for role_permission in roles_permissions]}

    async def disconnect_role_permission(self, data: RolePermissionData) -> None:
        if await self.role_permissions_repo.disconnect_role_permission_repo(data):
            role_or_permission_not_found()
        await self.role_permissions_repo.commit()

    async def disconnect_role_permissions(self, data: RolePermissionsData) -> None:
        if await self.role_permissions_repo.disconnect_role_permissions_repo(data):
            role_or_permissions_not_found()
        await self.role_permissions_repo.commit()

    async def disconnect_roles_permission(self, data: RolesPermissionData) -> None:
        if await self.role_permissions_repo.disconnect_roles_permission_repo(data):
            roles_or_permission_not_found()
        await self.role_permissions_repo.commit()

    async def disconnect_all_roles_permissions(self) -> None:
        if await self.role_permissions_repo.disconnect_all_role_permission_repo():
            roles_or_permissions_not_found()
        await self.role_permissions_repo.commit()
