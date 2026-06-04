from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas import TaskResponse, TaskUpdate
from app.application.task_service import TaskService
from app.infrastructure.database import get_db
from app.infrastructure.repositories import SQLAlchemyTaskRepository

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


def get_service(db: AsyncSession = Depends(get_db)) -> TaskService:
    return TaskService(SQLAlchemyTaskRepository(db))


@router.get("/", response_model=list[TaskResponse])
async def list_tasks(
    policy_id: UUID | None = None,
    service: TaskService = Depends(get_service),
) -> list[TaskResponse]:
    if policy_id:
        tasks = await service.get_tasks(policy_id)
    else:
        tasks = await service.get_all_tasks()
    return [TaskResponse.model_validate(t.__dict__) for t in tasks]


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: UUID,
    data: TaskUpdate,
    service: TaskService = Depends(get_service),
) -> TaskResponse:
    task = await service.update_task(task_id, data)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskResponse.model_validate(task.__dict__)
