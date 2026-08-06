from typing import Optional

import jwt
from datetime import timedelta, datetime

from fastapi import Depends, Response
from sqlalchemy import delete, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.annotation import Annotated

from dao.user import Tokens, User
from database.connection.database import get_async_session
from errors.api_error import expired_access_token, invalid_token
from service.cookies import set_cookie
from settings.api_config import JWT_SECRET_KEY, JWT_ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, REFRESH_TOKEN_EXPIRE_DAYS, \
    pwd_context


def generate_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({
        "exp": expire,
        "iat": datetime.now(),
        "type": "access"
    })
    access_token = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    return access_token


def generate_refresh_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({
        "exp": expire,
        "iat": datetime.now(),
        "type": "refresh"
    })
    refresh_token = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    return refresh_token


def access_token_check(access_token: str):
    try:
        jwt.decode(access_token, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    except jwt.ExpiredSignatureError:
        expired_access_token()
    except jwt.InvalidTokenError as e:
        invalid_token(e)


def refresh_token_check(refresh_token: str) -> Optional[int]:
    try:
        token = jwt.decode(refresh_token, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
        return token['user_id']
    except jwt.ExpiredSignatureError:
        expired_access_token()
    except jwt.InvalidTokenError as e:
        invalid_token(e)


async def gen_first_token(user_id: int, response: Response,
                          session: Annotated[AsyncSession, Depends(get_async_session)]):
    access_token = generate_access_token({"sub": user_id})
    refresh_token = generate_refresh_token({"sub": user_id})
    set_cookie(response, {"access": access_token, "refresh": refresh_token})
    hashed_refresh_token = pwd_context.hash(refresh_token)
    stmt_cr = insert(Tokens).values(user_id=user_id, token=hashed_refresh_token,
                                    expire=datetime.now() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS),
                                    created=datetime.now())
    await session.execute(stmt_cr)
    await session.commit()


async def del_refresh_token(email: str,
                            session: Annotated[AsyncSession, Depends(get_async_session)]):
    id_stmt = select(User.id).where(User.email == email)
    user_id = await session.execute(id_stmt).scalar_one_or_none()
    if user_id:
        del_stmt = delete(Tokens).where(Tokens.user_id == user_id)
        await session.execute(del_stmt)
    await session.commit()
