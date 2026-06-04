from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from uuid import UUID


class PolicyStatus(str, Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    PENDING = "pending"


class PolicyType(str, Enum):
    CAR = "car"
    HEALTH = "health"
    HOME = "home"
    LIFE = "life"


class TaskStatus(str, Enum):
    OPEN = "open"
    DONE = "done"
    DISMISSED = "dismissed"


class TaskType(str, Enum):
    RENEWAL = "renewal"
    REVIEW = "review"
    FOLLOWUP = "followup"


@dataclass
class Policy:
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


@dataclass
class Document:
    id: UUID
    policy_id: UUID
    filename: str
    file_path: str
    uploaded_at: datetime


@dataclass
class Analysis:
    id: UUID
    policy_id: UUID
    raw_text: str
    result_json: dict
    analyzed_at: datetime


@dataclass
class Task:
    id: UUID
    policy_id: UUID
    title: str
    description: str
    due_date: date | None
    status: TaskStatus
    task_type: TaskType
    created_at: datetime
