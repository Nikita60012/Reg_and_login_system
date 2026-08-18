import logging
from typing import Annotated
from fastapi import APIRouter, Depends

from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User

router = APIRouter(
    prefix="/reports",
    tags=["reports"],
)

MOCK_REPORTS = [
    {"id": 1, "title": "Отчёт А", "content": "Содержимое отчёта А"},
    {"id": 2, "title": "Отчёт Б", "content": "Содержимое отчёта Б"},
    {"id": 3, "title": "Отчёт В", "content": "Содержимое отчёта В"},
]


@router.get("/")
@require_permission("report", "read")
async def get_reports(current_user: Annotated[User, Depends(get_current_user)]):
    logging.info(f"User {current_user.id} requested reports list")
    return {"reports": MOCK_REPORTS}


@router.get("/{rep_id}")
@require_permission("report", "read")
async def get_report(rep_id: int, current_user: Annotated[User, Depends(get_current_user)]):
    for rep in MOCK_REPORTS:
        if rep["id"] == rep_id:
            logging.info(f"User {current_user.id} requested report {rep_id}")
            return {"report": rep}

    from src.exceptions.resource_errors import resource_not_found
    resource_not_found("Report", rep_id)


@router.post("/")
@require_permission("report", "create")
async def create_report(current_user: Annotated[User, Depends(get_current_user)]):
    new_rep = {"id": len(MOCK_REPORTS) + 1, "title": "Новый документ", "content": "Содержимое"}
    MOCK_REPORTS.append(new_rep)
    logging.info(f"User {current_user.id} created report")
    return {"message": "Report created", "report": new_rep}


@router.delete("/{rep_id}")
@require_permission("report", "delete")
async def delete_report(rep_id: int, current_user: Annotated[User, Depends(get_current_user)]):
    global MOCK_REPORTS
    MOCK_REPORTS = [rep for rep in MOCK_REPORTS if rep["id"] != rep_id]
    logging.info(f"User {current_user.id} deleted report {rep_id}")
    return {"message": f"Report {rep_id} deleted"}
