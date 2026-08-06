from dotenv import load_dotenv
import os

from passlib.context import CryptContext

load_dotenv()

PROJECT_NAME = os.getenv("PROJECT_NAME")
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
REFRESH_TOKEN_EXPIRE_DAYS = os.getenv("REFRESH_TOKEN_EXPIRE_DAYS")
COOKIE_SECURE = os.getenv("COOKIE_SECURE")
COOKIE_HTTPONLY = os.getenv("COOKIE_HTTPONLY")
COOKIE_SAMESITE = os.getenv("COOKIE_SAMESITE")
COOKIE_ACCESS_TOKEN = os.getenv("COOKIE_ACCESS_TOKEN")
COOKIE_REFRESH_TOKEN = os.getenv("COOKIE_REFRESH_TOKEN")
HASH_CRYPT_CONTEXT = os.getenv("HESH_CRYPT_CONTEXT")

pwd_context = CryptContext(schemes=[HASH_CRYPT_CONTEXT], deprecated="auto")

