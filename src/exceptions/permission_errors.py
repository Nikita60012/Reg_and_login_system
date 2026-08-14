import logging
from typing import NoReturn

from fastapi import HTTPException


def permission_denied_error(resource: str, action: str) -> NoReturn:
    logging.error(f"Unauthorized error, permission denied. Need {resource}.{action}")
    raise HTTPException(
        status_code=403,
        detail=f"Unauthorized error, permission denied. Need {resource}.{action}"
    )


def not_is_superuser(user_id: int) -> NoReturn:
    logging.error(f"User {user_id} try to use admin privilege")
    raise HTTPException(
        status_code=403,
        detail=f"User {user_id} is not a superuser"
    )


def user_blocked(user_id: int) -> NoReturn:
    logging.error(f"User {user_id} blocked")
    raise HTTPException(
        status_code=403,
        detail=f"User blocked"
    )
