import asyncio
import getpass
import sys
from pathlib import Path
from sqlalchemy import select

sys.path.insert(0, str(Path(__file__).parent.parent))
from src.utils.validators import is_valid_email
from src.core.database import get_async_db_session
from src.core.security import hash_password
from src.models.user import User


async def create_admin():
    print("" + "=" * 50)
    print("CREATE ADMIN")
    print("=" * 50)

    email = input("Email: ").strip()
    if not email or is_valid_email(email):
        return

    password = getpass.getpass("Password: ").strip()
    name = input("Name (default Admin): ").strip() or "Admin"
    surname = input("Surname (default Admin): ").strip() or "Admin"
    patronym = input("Patronym (default Admin): ").strip() or "Admin"

    async for session in get_async_db_session():
        result = await session.execute(
            select(User).where(User.email == email)
        )
        existing = result.scalar_one_or_none()

        if existing:
            print(f"User {email} already exists!")

        hashed = hash_password(password)

        new_admin = User(
            name=name,
            surname=surname,
            patronym=patronym,
            email=email,
            password=hashed,
            is_active=True,
            is_superuser=True
        )

        session.add(new_admin)
        await session.commit()

        print(f"Admin is created!")
        print(f"    ID: {new_admin.id}")
        print(f"    Email: {email}")
        print(f"    Name: {name}")
        print(f"    Surname: {surname}")
        print(f"    Patronym: {patronym}")


if __name__ == "__main__":
    asyncio.run(create_admin())
