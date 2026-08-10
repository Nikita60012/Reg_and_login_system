from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import Response, Request

from src.core.api_config import COOKIE_ACCESS_TOKEN, COOKIE_HTTPONLY, COOKIE_SAMESITE, COOKIE_SECURE, \
    ACCESS_TOKEN_EXPIRE_MINUTES, COOKIE_REFRESH_TOKEN, REFRESH_TOKEN_EXPIRE_DAYS


def set_cookie(response: Response, access: str, refresh: Optional[str] = None):
    response.set_cookie(key=COOKIE_ACCESS_TOKEN, value=access,
                        httponly=COOKIE_HTTPONLY, secure=COOKIE_SECURE,
                        samesite=COOKIE_SAMESITE,
                        expires=datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
                        path="/")
    if refresh:
        response.set_cookie(key=COOKIE_REFRESH_TOKEN, value=refresh,
                            httponly=COOKIE_HTTPONLY, secure=COOKIE_SECURE,
                            samesite=COOKIE_SAMESITE,
                            expires=datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS),
                            path="/")


def clear_tokens_cookies(response: Response):
    response.delete_cookie(COOKIE_ACCESS_TOKEN, path="/")
    response.delete_cookie(COOKIE_REFRESH_TOKEN, path="/")


def get_token_from_cookies(request: Request, token_type: str = "access") -> Optional[str]:
    cookie_name = COOKIE_ACCESS_TOKEN if token_type == "access" else COOKIE_REFRESH_TOKEN
    return request.cookies.get(cookie_name)
