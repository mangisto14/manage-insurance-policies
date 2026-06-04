import os
from datetime import datetime, timezone
from pathlib import Path
from uuid import UUID, uuid4

from app.domain.entities import Document
from app.domain.interfaces import DocumentRepository

UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", "/tmp/uploads"))


class DocumentService:
    def __init__(self, repo: DocumentRepository) -> None:
        self.repo = repo

    async def upload_document(self, policy_id: UUID, filename: str, content: bytes) -> Document:
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        safe_name = Path(filename).name
        file_path = UPLOAD_DIR / f"{uuid4()}_{safe_name}"
        file_path.write_bytes(content)

        document = Document(
            id=uuid4(),
            policy_id=policy_id,
            filename=safe_name,
            file_path=str(file_path),
            uploaded_at=datetime.now(tz=timezone.utc),
        )
        return await self.repo.create(document)

    async def get_document_text(self, document_id: UUID) -> str:
        document = await self.repo.get_by_id(document_id)
        if not document:
            raise ValueError(f"Document {document_id} not found")
        return Path(document.file_path).read_text(encoding="utf-8")
