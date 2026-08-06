import logging
from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, Query, HTTPException, Response, Request
from fastapi.params import Body
from sqlalchemy import select, delete
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from dao.user import Tokens
from service.cookies import set_cookie, get_token_from_cookies, clear_tokens_cookies
from service.tokens import generate_access_token, refresh_token_check, gen_first_token
from settings.api_config import JWT_SECRET_KEY, JWT_ALGORITHM, pwd_context
from src.errors.api_error import unexpected_error, user_already_exists, invalid_email_or_password
from src.database.connection.database import get_async_session
from src.dto.user import UserData, AuthData
from src.dao.user import User
from utils import email_check

router = APIRouter(
    prefix="/user",
    tags=["user"],
)


@router.post("/registration", tags=["registration"])
async def registration(user_data: Annotated[UserData, Body()],
                       session: Annotated[AsyncSession, Depends(get_async_session)],
                       response: Response,
                       is_superuser: Annotated[bool, Query] = False):
    try:
        is_busy = await email_check(email=user_data.email, session=session)
        if not is_busy:
            hashed_password = pwd_context.hash(user_data.password)
            statement = insert(User).values(name=user_data.name, surname=user_data.surname,
                                            patronym=user_data.patronym, email=user_data.email,
                                            password=hashed_password, is_superuser=is_superuser
                                            ).returning(User.id, User.email, User.password)
            result = await session.execute(statement)
            await session.commit()
            user_id = result.scalar()
            await gen_first_token(user_id, response, session)
            logging.info(f"User: {user_id} registered")
            return {"status": 200}
        else:
            user_already_exists(email=user_data.email)
    except HTTPException:
        raise
    except Exception as e:
        unexpected_error(e)


@router.get("/login", tags=["login"])
async def login(auth_data: Annotated[AuthData, Body()], response: Response,
                session: Annotated[AsyncSession, Depends(get_async_session)]):
    try:
        sel_stmt = select(User).where(User.email == auth_data.email)
        result = await session.execute(sel_stmt)
        user = result.scalar()
        if not user:
            invalid_email_or_password()
        if not pwd_context.verify(auth_data.password, user.password):
            invalid_email_or_password()
        del_stmt = delete(Tokens).where(Tokens.user_id == user.id)
        await session.execute(del_stmt)
        await session.commit()
        await gen_first_token(user.id, response, session)
        logging.info(f"User: {user.id} logged in")
        return {"status": 200}
    except HTTPException:
        raise
    except Exception as e:
        unexpected_error(e)


@router.post("/logout", tags=["logout"])
async def logout(request: Request, response: Response,
                 session: Annotated[AsyncSession, Depends(get_async_session)]):
    access_token = get_token_from_cookies(request)
    user_id = jwt.decode(access_token, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)["sub"]
    stmt = delete(Tokens).where(Tokens.user_id == user_id)
    await session.execute(stmt)
    await session.commit()
    clear_tokens_cookies(response)
    logging.info(f"User: {user_id} logged out")
    return {"status": 200}


@router.post("/delete_user", tags=["delete_user"])
async def delete_user(request: Request, response: Response,
                      session: Annotated[AsyncSession, Depends(get_async_session)]):
    access_token = get_token_from_cookies(request)
    user_id = jwt.decode(access_token, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)["sub"]
    stmt = delete(User).where(User.id == user_id)
    await session.execute(stmt)
    await session.commit()
    clear_tokens_cookies(response)
    logging.info(f"User: {user_id} deleted")
    return {"status": "200"}


@router.post("/refresh", tags=["refresh"])
async def refresh(request: Request, response: Response) -> dict:
    refresh_token = get_token_from_cookies(request, "refresh")
    user_id = refresh_token_check(refresh_token)
    access_token = generate_access_token({"sub": user_id})
    set_cookie(response, access_token)
    logging.info(f"User: {user_id} refreshed")
    return {"status": 200}
