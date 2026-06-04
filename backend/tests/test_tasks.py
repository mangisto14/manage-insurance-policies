from datetime import datetime, timezone
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from app.api.schemas import TaskUpdate
from app.application.task_service import TaskService
from app.domain.entities import Task, TaskStatus, TaskType


def make_task(**kwargs) -> Task:
    defaults = dict(
        id=uuid4(),
        policy_id=uuid4(),
        title="חדש פוליסה",
        description="פוליסה מתחדשת בעוד 30 ימים",
        due_date=None,
        status=TaskStatus.OPEN,
        task_type=TaskType.RENEWAL,
        created_at=datetime.now(tz=timezone.utc),
    )
    return Task(**{**defaults, **kwargs})


@pytest.mark.asyncio
async def test_get_all_tasks_empty(mock_task_repo: AsyncMock) -> None:
    mock_task_repo.get_all.return_value = []
    service = TaskService(mock_task_repo)

    result = await service.get_all_tasks()

    assert result == []


@pytest.mark.asyncio
async def test_get_tasks_by_policy(mock_task_repo: AsyncMock) -> None:
    policy_id = uuid4()
    tasks = [make_task(policy_id=policy_id), make_task(policy_id=policy_id)]
    mock_task_repo.get_by_policy.return_value = tasks
    service = TaskService(mock_task_repo)

    result = await service.get_tasks(policy_id)

    assert len(result) == 2
    mock_task_repo.get_by_policy.assert_called_once_with(policy_id)


@pytest.mark.asyncio
async def test_update_task_status(mock_task_repo: AsyncMock) -> None:
    task = make_task()
    updated = make_task(id=task.id, status=TaskStatus.DONE)
    mock_task_repo.get_by_id.return_value = task
    mock_task_repo.update.return_value = updated
    service = TaskService(mock_task_repo)

    result = await service.update_task(task.id, TaskUpdate(status=TaskStatus.DONE))

    assert result is not None
    mock_task_repo.update.assert_called_once()


@pytest.mark.asyncio
async def test_update_task_not_found(mock_task_repo: AsyncMock) -> None:
    mock_task_repo.get_by_id.return_value = None
    service = TaskService(mock_task_repo)

    result = await service.update_task(uuid4(), TaskUpdate(status=TaskStatus.DONE))

    assert result is None
