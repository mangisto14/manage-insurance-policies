from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.domain.entities import PolicyStatus, PolicyType, TaskStatus, TaskType


class PolicyCreate(BaseModel):
    name: str
    policy_number: str
    policy_type: PolicyType
    insurer: str
    renewal_date: date
    premium_amount: Decimal
    status: PolicyStatus = PolicyStatus.ACTIVE


class PolicyUpdate(BaseModel):
    name: str | None = None
    insurer: str | None = None
    renewal_date: date | None = None
    premium_amount: Decimal | None = None
    status: PolicyStatus | None = None


class PolicyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    policy_number: str
    policy_type: PolicyType
    insurer: str
    renewal_date: date
    premium_amount: Decimal
    status: PolicyStatus
    created_at: datetime
    updated_at: datetime


class DocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    policy_id: UUID
    filename: str
    uploaded_at: datetime


class AnalysisRequest(BaseModel):
    text: str


class AnalysisResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    policy_id: UUID
    result_json: dict
    analyzed_at: datetime


class TaskUpdate(BaseModel):
    status: TaskStatus


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    policy_id: UUID
    title: str
    description: str | None
    due_date: date | None
    status: TaskStatus
    task_type: TaskType
    created_at: datetime
