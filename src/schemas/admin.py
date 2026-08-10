from dataclasses import dataclass


@dataclass
class RegAdminData:
    name: str
    surname: str
    email: str
    password: str
    is_superuser: bool = True
    patronym: str = None
