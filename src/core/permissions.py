from functools import wraps

from src.exceptions.auth_errors import not_authenticated_error
from src.exceptions.permission_errors import permission_denied_error, user_blocked
from src.models.user import User


def has_permission(user: User, resource: str, action: str) -> bool:
    if user.is_superuser:
        return True
    if not user.role:
        return False
    for perm in user.role.permissions:
        if perm.resource == resource and perm.action == action:
            return True
    return False


def require_permission(resource: str, action: str):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            user = kwargs.get("current_user")
            if not user:
                not_authenticated_error()
            if not user.is_active:
                user_blocked(user.id)
            if not has_permission(user, resource, action):
                permission_denied_error(resource, action)
            return await func(*args, **kwargs)

        return wrapper

    return decorator
