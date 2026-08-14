from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from repositories.permission_repository import PermissionRepository
from repositories.role_permissions_repository import RolePermissionsRepository
from repositories.role_repository import RoleRepository
from services.user_management_service import UserManagementService
from src.core.database import get_async_db_session
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.services.admin_service import AdminService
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


async def get_admin_service(
        token_repo: TokenRepository = Depends(get_token_repository),
        user_repo: UserRepository = Depends(get_user_repository),
        permission_repo: PermissionRepository = Depends(get_permission_repository),
        role_repo: RoleRepository = Depends(get_role_repository),
        role_permissions_repo: RolePermissionsRepository = Depends(get_role_permissions_repository)
) -> AdminService:
    return AdminService(token_repo, user_repo, permission_repo, role_repo, role_permissions_repo)
