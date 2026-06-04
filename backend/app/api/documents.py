from uuid import UUID

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas import DocumentResponse
from app.application.document_service import DocumentService
from app.infrastructure.database import get_db
from app.infrastructure.repositories import SQLAlchemyDocumentRepository

router = APIRouter(prefix="/api/documents", tags=["documents"])

ALLOWED_CONTENT_TYPES = {"application/pdf", "text/plain"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def get_service(db: AsyncSession = Depends(get_db)) -> DocumentService:
    return DocumentService(SQLAlchemyDocumentRepository(db))


@router.post("/upload/{policy_id}", response_model=DocumentResponse, status_code=201)
async def upload_document(
    policy_id: UUID,
    file: UploadFile = File(...),
    service: DocumentService = Depends(get_service),
) -> DocumentResponse:
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(status_code=400, detail="Only PDF and plain text files are allowed")

    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="File size exceeds the 10 MB limit")

    document = await service.upload_document(policy_id, file.filename or "document", content)
    return DocumentResponse.model_validate(document.__dict__)
