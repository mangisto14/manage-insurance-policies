from uuid import UUID

from app.api.schemas import TaskUpdate
from app.domain.entities import Task
from app.domain.interfaces import TaskRepository


class TaskService:
    def __init__(self, repo: TaskRepository) -> None:
        self.repo = repo

    async def get_all_tasks(self) -> list[Task]:
        return await self.repo.get_all()

    async def get_tasks(self, policy_id: UUID) -> list[Task]:
        return await self.repo.get_by_policy(policy_id)

    async def update_task(self, task_id: UUID, data: TaskUpdate) -> Task | None:
        task = await self.repo.get_by_id(task_id)
        if not task:
            return None
        task.status = data.status
        return await self.repo.update(task)
