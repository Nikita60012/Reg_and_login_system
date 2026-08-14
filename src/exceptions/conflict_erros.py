import logging
from typing import NoReturn
from fastapi import HTTPException


def account_can_be_restored(email: str) -> NoReturn:
    logging.error(f"Account: {email} is existed. It can be restored")
    raise HTTPException(
        status_code=409,
        detail=f"Account: {email} is existed. It can be restored"
    )