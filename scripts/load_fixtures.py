import asyncio
import sys
from pathlib import Path
from sqlalchemy import select

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.database import get_async_db_session
from src.core.security import hash_password
from src.models import User, Role, Permission, RolePermission


async def load_fixtures():
    print("Loading test data...")

    async for session in get_async_db_session():
        existing_roles = await session.execute(select(Role))
        if existing_roles.scalars().first():
            print("Data already exists, skipp load")
            return

        permissions = [
            Permission(name="read_projects", resource="project", action="read", description="Просмотр проектов"),
            Permission(name="update_projects", resource="project", action="update",
                       description="Редактирование проектов"),
            Permission(name="read_documents", resource="document", action="read", description="Просмотр документов"),
            Permission(name="create_documents", resource="document", action="create",
                       description="Создание документов"),
            Permission(name="delete_documents", resource="document", action="delete",
                       description="Удаление документов"),
            Permission(name="read_reports", resource="report", action="read", description="Просмотр отчетов"),
        ]
        session.add_all(permissions)
        await session.flush()

        admin_role = Role(name="Admin", description="Администратор")
        manager_role = Role(name="Manager", description="Менеджер")
        guest_role = Role(name="Guest", description="Гостевой доступ")
        session.add_all([admin_role, manager_role, guest_role])
        await session.flush()

        for perm in permissions:
            session.add(RolePermission(role_id=admin_role.id, permission_id=perm.id))

        session.add(RolePermission(role_id=manager_role.id, permission_id=permissions[0].id))  # view_projects
        session.add(RolePermission(role_id=manager_role.id, permission_id=permissions[1].id))  # edit_projects
        session.add(RolePermission(role_id=manager_role.id, permission_id=permissions[2].id))  # view_documents

        session.add(RolePermission(role_id=guest_role.id, permission_id=permissions[0].id))  # view_projects
        session.add(RolePermission(role_id=guest_role.id, permission_id=permissions[5].id))  # view_reports

        hashed_pass = hash_password("Admin123!")

        admin_user = User(
            name="Admin",
            surname="System",
            patronym=None,
            email="admin@test.com",
            password=hashed_pass,
            is_active=True,
            is_superuser=True,
            role=admin_role
        )

        manager_user = User(
            name="Manager",
            surname="User",
            patronym=None,
            email="manager@test.com",
            password=hashed_pass,
            is_active=True,
            is_superuser=False,
            role=manager_role
        )

        guest_user = User(
            name="Guest",
            surname="User",
            patronym=None,
            email="guest@test.com",
            password=hashed_pass,
            is_active=True,
            is_superuser=False,
            role=guest_role
        )

        session.add_all([admin_user, manager_user, guest_user])
        await session.commit()

        print("Test data successfully loaded!")
        print(f"   - Admin: admin@test.com / Admin123!")
        print(f"   - Manager: manager@test.com / Admin123!")
        print(f"   - Guest: guest@test.com / Admin123!")


if __name__ == "__main__":
    asyncio.run(load_fixtures())
