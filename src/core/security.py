from typing import Optional

import jwt

from fastapi import Depends
from passlib.context import CryptContext
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.annotation import Annotated

from src.exceptions.rights_errors import not_is_superuser
from src.exceptions.valid_errors import invalid_token, user_not_found
from src.models.token import Token
from src.models.user import User
from src.core.database import get_async_db_session
from src.exceptions.rights_errors import  access_token_expire_error
from src.core.api_config import JWT_SECRET_KEY, JWT_ALGORITHM, HASH_CRYPT_CONTEXT
from src.utils.tokens import build_access_token, build_refresh_token

pwd_context = CryptContext(schemes=[HASH_CRYPT_CONTEXT], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def verify_admin(admin_data: User) -> None:
    if not admin_data:
        user_not_found()
    if not admin_data.is_superuser:
        not_is_superuser(admin_data.id)


def create_access_token(data: dict) -> str:
    to_encode = build_access_token(data)
    return jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)


def create_refresh_token(data: dict) -> str:
    to_encode = build_refresh_token(data)
    return jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)


def access_token_check(access_token: str) -> int:
    try:
        token = jwt.decode(access_token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        return int(token["sub"])
    except jwt.ExpiredSignatureError:
        access_token_expire_error()
    except jwt.InvalidTokenError as e:
        invalid_token(e)


def refresh_token_check(refresh_token: str) -> int:
    try:
        token = jwt.decode(refresh_token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        return int(token["sub"])
    except jwt.ExpiredSignatureError:
        access_token_expire_error()
    except jwt.InvalidTokenError as e:
        invalid_token(e)


async def del_refresh_token(email: str,
                            session: Annotated[AsyncSession, Depends(get_async_db_session)]):
    id_stmt = select(User.id).where(User.email == email)
    user_id = await session.execute(id_stmt).scalar_one_or_none()
    if user_id:
        del_stmt = delete(Token).where(Token.user_id == user_id)
        await session.execute(del_stmt)
    await session.commit()
