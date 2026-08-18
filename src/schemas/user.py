from typing import Optional

from pydantic import field_validator, BaseModel, model_validator

from src.core.api_config import MIN_PASS_LENGTH_CHARACTERS


class UserData(BaseModel):
    name: str
    surname: str
    patronym: Optional[str] = None
    email: str

    class Config:
        from_attributes = True


class FullUserData(UserData):
    id: int
    patronym: Optional[str] = None
    is_active: bool
    is_superuser: bool
    role_id: Optional[int] = None


class ChangeUserRole(BaseModel):
    id: int
    role_id: int


class RegUserData(UserData):
    password: str
    password_confirm: str

    @field_validator('password')
    @classmethod
    def validate_password(cls, new_pass: str) -> str:
        if len(new_pass) < MIN_PASS_LENGTH_CHARACTERS:
            raise ValueError('Password must be at least 8 characters')
        if not any(c.isdigit() for c in new_pass):
            raise ValueError('Password must contain at least one digit')
        if not any(c.isupper() for c in new_pass):
            raise ValueError('Password must contain at least one uppercase letter')
        return new_pass

    @model_validator(mode='after')
    def check_passwords(self) -> 'RegUserData':
        if self.password != self.password_confirm:
            raise ValueError('Passwords must match')
        return self


class AuthData(BaseModel):
    email: str
    password: str


class PassChange(BaseModel):
    current_password: str
    new_password: str

    @field_validator('new_password')
    @classmethod
    def validate_password(cls, new_pass: str) -> str:
        if len(new_pass) < MIN_PASS_LENGTH_CHARACTERS:
            raise ValueError('Password must be at least 8 characters')
        if not any(c.isdigit() for c in new_pass):
            raise ValueError('Password must contain at least one digit')
        if not any(c.isupper() for c in new_pass):
            raise ValueError('Password must contain at least one uppercase letter')
        return new_pass

    @model_validator(mode='after')
    def check_passwords(self) -> 'PassChange':
        if self.new_password == self.current_password:
            raise ValueError('New password must be different from current')
        return self
