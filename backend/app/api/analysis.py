from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas import AnalysisRequest, AnalysisResponse
from app.application.analysis_service import AnalysisService
from app.infrastructure.database import get_db
from app.infrastructure.repositories import SQLAlchemyAnalysisRepository, SQLAlchemyTaskRepository

router = APIRouter(prefix="/api/analysis", tags=["analysis"])


def get_service(db: AsyncSession = Depends(get_db)) -> AnalysisService:
    return AnalysisService(
        analysis_repo=SQLAlchemyAnalysisRepository(db),
        task_repo=SQLAlchemyTaskRepository(db),
    )


@router.post("/{policy_id}", response_model=AnalysisResponse, status_code=201)
async def analyze_policy(
    policy_id: UUID,
    data: AnalysisRequest,
    service: AnalysisService = Depends(get_service),
) -> AnalysisResponse:
    if not data.text.strip():
        raise HTTPException(status_code=400, detail="Policy text cannot be empty")
    analysis = await service.analyze_policy(policy_id, data.text)
    return AnalysisResponse.model_validate(analysis.__dict__)


@router.get("/{policy_id}", response_model=list[AnalysisResponse])
async def list_analyses(
    policy_id: UUID,
    service: AnalysisService = Depends(get_service),
) -> list[AnalysisResponse]:
    analyses = await service.get_analyses(policy_id)
    return [AnalysisResponse.model_validate(a.__dict__) for a in analyses]
