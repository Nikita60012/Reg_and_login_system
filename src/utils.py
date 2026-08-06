from typing import Annotated

from fastapi import Query, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from dao.user import User
from database.connection.database import get_async_session


async def email_check(email: Annotated[str, Query],
                      session: Annotated[AsyncSession, Depends(get_async_session)]):
    stmt = select(User).where(User.email == email)
    result = await session.execute(stmt)
    email = result.one_or_none()
    if email is None:
        return False
    else:
        return True