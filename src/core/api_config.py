from dotenv import load_dotenv
import os

load_dotenv()

PROJECT_NAME = os.getenv("PROJECT_NAME")
HOST = os.getenv("HOST")
PORT = int(os.getenv("PORT"))

HASH_CRYPT_CONTEXT = os.getenv("HASH_CRYPT_CONTEXT")
CLEANUP_DAYS = os.getenv("CLEANUP_DAYS")
MIN_PASS_LENGTH_CHARACTERS = int(os.getenv("MIN_PASS_LENGTH_CHARACTERS", "8"))

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
if JWT_SECRET_KEY in [None, "", "change_me_in_production_use_secrets_token_hex_32"]:
    print("⚠️  WARNING: JWT_SECRET_KEY is not set or uses default value!")
    print("   Generate a secure key with:")
    print("   python -c \"import secrets; print(secrets.token_hex(32))\"")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = float(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))
REFRESH_TOKEN_EXPIRE_DAYS = float(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS"))

COOKIE_SECURE = os.getenv("COOKIE_SECURE", "False").lower() == "true"
COOKIE_HTTPONLY = os.getenv("COOKIE_HTTPONLY", "True").lower() == "true"
COOKIE_SAMESITE = os.getenv("COOKIE_SAMESITE")
COOKIE_ACCESS_TOKEN = os.getenv("COOKIE_ACCESS_TOKEN")
COOKIE_REFRESH_TOKEN = os.getenv("COOKIE_REFRESH_TOKEN")
