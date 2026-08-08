from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import get_async_db_session
from repositories.admin_repository import AdminRepository
from repositories.token_repository import TokenRepository
from repositories.user_repository import UserRepository
from services.auth_service import AuthService
from services.user_service import UserService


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