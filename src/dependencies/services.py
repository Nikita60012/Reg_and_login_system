from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import get_async_db_session
from src.repositories.admin_repository import AdminRepository
from src.repositories.token_repository import TokenRepository
from src.repositories.user_repository import UserRepository
from src.services.admin_service import AdminService
from src.services.auth_service import AuthService
from src.services.user_service import UserService


async def get_user_repository(
        session: AsyncSession = Depends(get_async_db_session)
) -> UserRepository:
    return UserRepository(session)


async def get_token_repository(
        session: AsyncSession = Depends(get_async_db_session)
) -> TokenRepository:
    return TokenRepository(session)


async def get_admin_repository(
        session: AsyncSession = Depends(get_async_db_session)
) -> AdminRepository:
    return AdminRepository(session)


async def get_auth_service(
        user_repo: UserRepository = Depends(get_user_repository),
        token_repo: TokenRepository = Depends(get_token_repository),
) -> AuthService:
    return AuthService(user_repo, token_repo)


async def get_user_service(
        user_repo: UserRepository = Depends(get_user_repository),
        token_repo: TokenRepository = Depends(get_token_repository)
) -> UserService:
    return UserService(user_repo, token_repo)


async def get_admin_service(
        admin_repo: AdminRepository = Depends(get_admin_repository),
        token_repo: TokenRepository = Depends(get_token_repository),
        user_repo: UserRepository = Depends(get_user_repository)
) -> AdminService:
    return AdminService(admin_repo, token_repo, user_repo)
