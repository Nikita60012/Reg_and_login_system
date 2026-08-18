import logging
from typing import Annotated
from fastapi import APIRouter, Depends

from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User

router = APIRouter(
    prefix="/documents",
    tags=["documents"],
)

# Mock-данные
MOCK_REPORTS = [
    {"id": 1, "title": "Документ А", "content": "Содержимое документа А"},
    {"id": 2, "title": "Документ Б", "content": "Содержимое документа Б"},
    {"id": 3, "title": "Документ В", "content": "Содержимое документа В"},
]


@router.get("/")
@require_permission("document", "read")
async def get_documents(current_user: Annotated[User, Depends(get_current_user)]):
    logging.info(f"User {current_user.id} requested documents list")
    return {"documents": MOCK_REPORTS}


@router.get("/{doc_id}")
@require_permission("document", "read")
async def get_document(doc_id: int, current_user: Annotated[User, Depends(get_current_user)]):
    for doc in MOCK_REPORTS:
        if doc["id"] == doc_id:
            logging.info(f"User {current_user.id} requested document {doc_id}")
            return {"document": doc}

    from src.exceptions.resource_errors import resource_not_found
    resource_not_found("Document", doc_id)


@router.post("/")
@require_permission("document", "create")
async def create_document(current_user: Annotated[User, Depends(get_current_user)]):
    new_doc = {"id": len(MOCK_REPORTS) + 1, "title": "Новый документ", "content": "Содержимое"}
    MOCK_REPORTS.append(new_doc)
    logging.info(f"User {current_user.id} created document")
    return {"message": "Document created", "document": new_doc}


@router.delete("/{doc_id}")
@require_permission("document", "delete")
async def delete_document(doc_id: int, current_user: Annotated[User, Depends(get_current_user)]):
    global MOCK_REPORTS
    MOCK_DOCUMENTS = [doc for doc in MOCK_DOCUMENTS if doc["id"] != doc_id]
    logging.info(f"User {current_user.id} deleted document {doc_id}")
    return {"message": f"Document {doc_id} deleted"}