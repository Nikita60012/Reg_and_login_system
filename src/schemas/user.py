from dataclasses import dataclass

@dataclass
class RegUserData:
    name: str
    surname: str
    email: str
    password: str
    patronym: str = None

@dataclass
class UserData:
    name: str
    surname: str
    email: str
    patronym: str = None

@dataclass
class PassChange:
    current_password: str
    new_password: str

@dataclass
class AuthData:
    email: str
    password: str