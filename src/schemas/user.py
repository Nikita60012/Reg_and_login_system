from pydantic import field_validator, BaseModel

from src.core.api_config import MIN_PASS_LENGTH_CHARACTERS


class UserData(BaseModel):
    name: str
    surname: str
    patronym: str = None
    email: str


class FullUserData(UserData):
    id: int
    is_active: bool
    is_superuser: bool
    role_id: int

class ChangeUserRole(BaseModel):
    id: int
    role_id: int

class RegUserData(UserData):
    password: str


class AuthData(BaseModel):
    email: str
    password: str


class PassChange(BaseModel):
    current_password: str
    new_password: str

    @field_validator(["new_password"])
    @classmethod
    def validate_password(cls, new_pass: str) -> str:
        if len(new_pass) < MIN_PASS_LENGTH_CHARACTERS:
            raise ValueError('Password must be at least 8 characters')
        if not any(c.isdigit() for c in new_pass):
            raise ValueError('Password must contain at least one digit')
        if not any(c.isupper() for c in new_pass):
            raise ValueError('Password must contain at least one uppercase letter')
        if new_pass == cls.current_password:
            raise ValueError('Password is same as current password')
        return new_pass
