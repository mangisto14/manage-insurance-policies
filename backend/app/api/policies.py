from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas import PolicyCreate, PolicyResponse, PolicyUpdate
from app.application.policy_service import PolicyService
from app.infrastructure.database import get_db
from app.infrastructure.repositories import SQLAlchemyPolicyRepository

router = APIRouter(prefix="/api/policies", tags=["policies"])


def get_service(db: AsyncSession = Depends(get_db)) -> PolicyService:
    return PolicyService(SQLAlchemyPolicyRepository(db))


@router.get("/", response_model=list[PolicyResponse])
async def list_policies(service: PolicyService = Depends(get_service)) -> list[PolicyResponse]:
    policies = await service.list_policies()
    return [PolicyResponse.model_validate(p.__dict__) for p in policies]


@router.post("/", response_model=PolicyResponse, status_code=status.HTTP_201_CREATED)
async def create_policy(
    data: PolicyCreate,
    service: PolicyService = Depends(get_service),
) -> PolicyResponse:
    policy = await service.create_policy(data)
    return PolicyResponse.model_validate(policy.__dict__)


@router.get("/{policy_id}", response_model=PolicyResponse)
async def get_policy(
    policy_id: UUID,
    service: PolicyService = Depends(get_service),
) -> PolicyResponse:
    policy = await service.get_policy(policy_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    return PolicyResponse.model_validate(policy.__dict__)


@router.put("/{policy_id}", response_model=PolicyResponse)
async def update_policy(
    policy_id: UUID,
    data: PolicyUpdate,
    service: PolicyService = Depends(get_service),
) -> PolicyResponse:
    policy = await service.update_policy(policy_id, data)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    return PolicyResponse.model_validate(policy.__dict__)


@router.delete("/{policy_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_policy(
    policy_id: UUID,
    service: PolicyService = Depends(get_service),
) -> None:
    deleted = await service.delete_policy(policy_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Policy not found")
