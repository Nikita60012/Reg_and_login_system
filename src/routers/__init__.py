from fastapi import FastAPI


def include_routers(app: FastAPI):
    from src.routers.account import account
    from src.routers.auth import auth
    from src.routers.admin import roles, tokens, permissions, admins, role_permissions
    from src.routers.manager import users
    from src.routers.resources import projects, documents, reports

    app.include_router(account.router)
    app.include_router(auth.router)
    app.include_router(users.router)
    app.include_router(roles.router)
    app.include_router(role_permissions.router)
    app.include_router(tokens.router)
    app.include_router(permissions.router)
    app.include_router(admins.router)
    app.include_router(projects.router)
    app.include_router(documents.router)
    app.include_router(reports.router)