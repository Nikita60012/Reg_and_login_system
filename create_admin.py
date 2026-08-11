import asyncio
import getpass

from src.core.database import get_async_db_session
from src.core.security import hash_password
from src.models.user import User
from sqlalchemy import select


async def create_admin():

    print("\n" + "=" * 50)
    print("CREATE ADMIN")
    print("=" * 50)

    email = input("📧 Email: ").strip()
    if not email:
        return

    password = getpass.getpass("Password (min 8 characters): ").strip()
    if len(password) < 8:
        print("Password must be at least 8 characters long")
        return

    name = input("👤 Name (default Admin): ").strip() or "Admin"
    surname = input("👤 Surname (default Admin): ").strip() or "Admin"
    patronym = input("👤 Patronym (default Admin): ").strip() or "Admin"

    async for session in get_async_db_session():
        result = await session.execute(
            select(User).where(User.email == email)
        )
        existing = result.scalar_one_or_none()

        if existing:
            print(f"\nUser {email} already exists!")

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

        print(f"\nAdmin is created!")
        print(f"   ID: {new_admin.id}")
        print(f"   Email: {email}")
        print(f"   Name: {name}")
        print(f"   Surname: {surname}")
        print(f"   Patronym: {patronym}")


if __name__ == "__main__":
    asyncio.run(create_admin())