import logging
from typing import Annotated
from fastapi import APIRouter, Depends

from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User

router = APIRouter(
    prefix="/projects",
    tags=["projects"],
)

MOCK_PROJECTS = [
    {"id": 1, "title": "Проект А", "content": "Содержимое проекта А"},
    {"id": 2, "title": "Проект Б", "content": "Содержимое проекта Б"},
    {"id": 3, "title": "Проект В", "content": "Содержимое проекта В"},
]


@router.get("/")
@require_permission("project", "read")
async def get_projects(current_user: Annotated[User, Depends(get_current_user)]):
    logging.info(f"User {current_user.id} requested projects list")
    return {"projects": MOCK_PROJECTS}


@router.get("/{proj_id}")
@require_permission("project", "read")
async def get_project(proj_id: int, current_user: Annotated[User, Depends(get_current_user)]):
    for proj in MOCK_PROJECTS:
        if proj["id"] == proj_id:
            logging.info(f"User {current_user.id} requested project {proj_id}")
            return {"project": proj}

    from src.exceptions.resource_errors import resource_not_found
    resource_not_found("Project", proj_id)


@router.post("/")
@require_permission("project", "create")
async def create_project(current_user: Annotated[User, Depends(get_current_user)]):
    new_proj = {"id": len(MOCK_PROJECTS) + 1, "title": "Новый документ", "content": "Содержимое"}
    MOCK_PROJECTS.append(new_proj)
    logging.info(f"User {current_user.id} created project")
    return {"message": "Project created", "project": new_proj}


@router.delete("/{proj_id}")
@require_permission("project", "delete")
async def delete_project(proj_id: int, current_user: Annotated[User, Depends(get_current_user)]):
    global MOCK_PROJECTS
    MOCK_PROJECTS = [proj for proj in MOCK_PROJECTS if proj["id"] != proj_id]
    logging.info(f"User {current_user.id} deleted project {proj_id}")
    return {"message": f"Project {proj_id} deleted"}
