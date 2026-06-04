from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.entities import Analysis, Task, TaskStatus, TaskType
from app.domain.interfaces import AnalysisRepository, TaskRepository
from app.infrastructure.ai_agent import PolicyAnalysisResult, run_analysis


class AnalysisService:
    def __init__(self, analysis_repo: AnalysisRepository, task_repo: TaskRepository) -> None:
        self.analysis_repo = analysis_repo
        self.task_repo = task_repo

    async def analyze_policy(self, policy_id: UUID, text: str) -> Analysis:
        result: PolicyAnalysisResult = await run_analysis(text)

        now = datetime.now(tz=timezone.utc)
        analysis = Analysis(
            id=uuid4(),
            policy_id=policy_id,
            raw_text=text,
            result_json=result.model_dump(mode="json"),
            analyzed_at=now,
        )
        saved = await self.analysis_repo.create(analysis)

        for suggestion in result.generated_tasks:
            try:
                task_type = TaskType(suggestion.task_type)
            except ValueError:
                task_type = TaskType.FOLLOWUP

            task = Task(
                id=uuid4(),
                policy_id=policy_id,
                title=suggestion.title,
                description=suggestion.description,
                due_date=suggestion.due_date,
                status=TaskStatus.OPEN,
                task_type=task_type,
                created_at=now,
            )
            await self.task_repo.create(task)

        return saved

    async def get_analyses(self, policy_id: UUID) -> list[Analysis]:
        return await self.analysis_repo.get_by_policy(policy_id)
