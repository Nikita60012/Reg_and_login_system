from fastapi import Depends, HTTPException

from dependencies.services import get_auth_service
from services.auth_service import AuthService


async def get_current_user(
    service: AuthService = Depends(get_auth_service)
):
    user = await service.get_current_user()
    if not user:
        raise HTTPException(401, "Not authenticated")
    return user

async def get_current_admin(
    current_user = Depends(get_current_user)
):
    if not current_user.is_superuser:
        raise HTTPException(403, "Admin access required")
    return current_user