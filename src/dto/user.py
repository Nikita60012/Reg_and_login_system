from dataclasses import dataclass

@dataclass
class UserData:
    name: str
    surname: str
    email: str
    password: str
    password_rep: str
    patronym: str = None

@dataclass
class AuthData:
    email: str
    password: str