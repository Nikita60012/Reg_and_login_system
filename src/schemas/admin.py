from pydantic import BaseModel


class RegAdminData(BaseModel):
    name: str
    surname: str
    email: str
    password: str
    is_superuser: bool = True
    patronym: str = None

    class Config:
        from_attributes = True
