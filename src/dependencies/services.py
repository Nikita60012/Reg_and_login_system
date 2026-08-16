from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.repositories.permission_repository import PermissionRepository
from src.repositories.role_permissions_repository import RolePermissionsRepository
from src.repositories.role_repository import RoleRepository
from src.services.admin_service.permission_management_service import PermissionManagementService
from src.services.admin_service.role_management_service import RoleManagementService
from src.services.admin_service.role_permission_service import RolePermissionService
from src.services.admin_service.token_management_service import TokenManagementService
from src.services.user_management_service import UserManagementService
from src.core.database import get_async_db_session
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.services.admin_service.admin_management_service import AdminManagementService
from src.services.auth_service import AuthService
from src.services.account_service import AccountService


async def get_user_repository(
        session: AsyncSession = Depends(get_async_db_session)
) -> UserRepository:
    return UserRepository(session)


async def get_token_repository(
        session: AsyncSession = Depends(get_async_db_session)
) -> TokenRepository:
    return TokenRepository(session)


async def get_permission_repository(
        session: AsyncSession = Depends(get_async_db_session)
) -> PermissionRepository:
    return PermissionRepository(session)


async def get_role_repository(
        session: AsyncSession = Depends(get_async_db_session)
) -> RoleRepository:
    return RoleRepository(session)


async def get_role_permissions_repository(
        session: AsyncSession = Depends(get_async_db_session)
) -> RolePermissionsRepository:
    return RolePermissionsRepository(session)


async def get_auth_service(
        user_repo: UserRepository = Depends(get_user_repository),
        token_repo: TokenRepository = Depends(get_token_repository),
) -> AuthService:
    return AuthService(user_repo, token_repo)


async def get_account_service(
        user_repo: UserRepository = Depends(get_user_repository),
        token_repo: TokenRepository = Depends(get_token_repository)
) -> AccountService:
    return AccountService(user_repo, token_repo)


async def get_user_management_service(
        user_repo: UserRepository = Depends(get_user_repository),
        token_repo: TokenRepository = Depends(get_token_repository)
) -> UserManagementService:
    return UserManagementService(user_repo, token_repo)


async def get_admin_management_service(
        user_repo: UserRepository = Depends(get_user_repository)) -> AdminManagementService:
    return AdminManagementService(user_repo)


async def get_permission_management_service(
        permission_repo: PermissionRepository = Depends(get_permission_repository)) -> PermissionManagementService:
    return PermissionManagementService(permission_repo)


async def get_role_management_service(
        role_repo: RoleRepository = Depends(get_role_repository)) -> RoleManagementService:
    return RoleManagementService(role_repo)


async def get_role_permissions_service(
        role_repo: RoleRepository = Depends(get_role_repository),
        permission_repo: PermissionRepository = Depends(get_permission_repository),
        role_permissions_repo: RolePermissionsRepository = Depends(get_role_permissions_repository)
) -> RolePermissionsRepository:
    return RolePermissionService(role_repo, permission_repo, role_permissions_repo)


async def get_token_management_service(
        token_repo: TokenRepository = Depends(get_token_repository)) -> TokenManagementService:
    return TokenManagementService(token_repo)
