from decimal import Decimal
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities import (
    Analysis,
    Document,
    Policy,
    PolicyStatus,
    PolicyType,
    Task,
    TaskStatus,
    TaskType,
)
from app.domain.interfaces import (
    AnalysisRepository,
    DocumentRepository,
    PolicyRepository,
    TaskRepository,
)
from app.infrastructure.models import AnalysisModel, DocumentModel, PolicyModel, TaskModel


class SQLAlchemyPolicyRepository(PolicyRepository):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_all(self) -> list[Policy]:
        result = await self.session.execute(select(PolicyModel))
        return [self._to_entity(m) for m in result.scalars().all()]

    async def get_by_id(self, policy_id: UUID) -> Policy | None:
        result = await self.session.execute(
            select(PolicyModel).where(PolicyModel.id == policy_id)
        )
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def create(self, policy: Policy) -> Policy:
        model = self._to_model(policy)
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)

    async def update(self, policy: Policy) -> Policy:
        result = await self.session.execute(
            select(PolicyModel).where(PolicyModel.id == policy.id)
        )
        model = result.scalar_one()
        model.name = policy.name
        model.insurer = policy.insurer
        model.renewal_date = policy.renewal_date
        model.premium_amount = policy.premium_amount
        model.status = policy.status.value
        model.updated_at = policy.updated_at
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)

    async def delete(self, policy_id: UUID) -> None:
        result = await self.session.execute(
            select(PolicyModel).where(PolicyModel.id == policy_id)
        )
        model = result.scalar_one_or_none()
        if model:
            await self.session.delete(model)
            await self.session.commit()

    def _to_entity(self, model: PolicyModel) -> Policy:
        return Policy(
            id=model.id,
            name=model.name,
            policy_number=model.policy_number,
            policy_type=PolicyType(model.policy_type),
            insurer=model.insurer,
            renewal_date=model.renewal_date,
            premium_amount=Decimal(str(model.premium_amount)),
            status=PolicyStatus(model.status),
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def _to_model(self, entity: Policy) -> PolicyModel:
        return PolicyModel(
            id=entity.id,
            name=entity.name,
            policy_number=entity.policy_number,
            policy_type=entity.policy_type.value,
            insurer=entity.insurer,
            renewal_date=entity.renewal_date,
            premium_amount=entity.premium_amount,
            status=entity.status.value,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )


class SQLAlchemyDocumentRepository(DocumentRepository):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, document_id: UUID) -> Document | None:
        result = await self.session.execute(
            select(DocumentModel).where(DocumentModel.id == document_id)
        )
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def get_by_policy(self, policy_id: UUID) -> list[Document]:
        result = await self.session.execute(
            select(DocumentModel).where(DocumentModel.policy_id == policy_id)
        )
        return [self._to_entity(m) for m in result.scalars().all()]

    async def create(self, document: Document) -> Document:
        model = DocumentModel(
            id=document.id,
            policy_id=document.policy_id,
            filename=document.filename,
            file_path=document.file_path,
            uploaded_at=document.uploaded_at,
        )
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)

    def _to_entity(self, model: DocumentModel) -> Document:
        return Document(
            id=model.id,
            policy_id=model.policy_id,
            filename=model.filename,
            file_path=model.file_path,
            uploaded_at=model.uploaded_at,
        )


class SQLAlchemyAnalysisRepository(AnalysisRepository):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_policy(self, policy_id: UUID) -> list[Analysis]:
        result = await self.session.execute(
            select(AnalysisModel).where(AnalysisModel.policy_id == policy_id)
        )
        return [self._to_entity(m) for m in result.scalars().all()]

    async def create(self, analysis: Analysis) -> Analysis:
        model = AnalysisModel(
            id=analysis.id,
            policy_id=analysis.policy_id,
            raw_text=analysis.raw_text,
            result_json=analysis.result_json,
            analyzed_at=analysis.analyzed_at,
        )
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)

    def _to_entity(self, model: AnalysisModel) -> Analysis:
        return Analysis(
            id=model.id,
            policy_id=model.policy_id,
            raw_text=model.raw_text,
            result_json=model.result_json,
            analyzed_at=model.analyzed_at,
        )


class SQLAlchemyTaskRepository(TaskRepository):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_all(self) -> list[Task]:
        result = await self.session.execute(select(TaskModel))
        return [self._to_entity(m) for m in result.scalars().all()]

    async def get_by_id(self, task_id: UUID) -> Task | None:
        result = await self.session.execute(
            select(TaskModel).where(TaskModel.id == task_id)
        )
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def get_by_policy(self, policy_id: UUID) -> list[Task]:
        result = await self.session.execute(
            select(TaskModel).where(TaskModel.policy_id == policy_id)
        )
        return [self._to_entity(m) for m in result.scalars().all()]

    async def create(self, task: Task) -> Task:
        model = TaskModel(
            id=task.id,
            policy_id=task.policy_id,
            title=task.title,
            description=task.description,
            due_date=task.due_date,
            status=task.status.value,
            task_type=task.task_type.value,
            created_at=task.created_at,
        )
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)

    async def update(self, task: Task) -> Task:
        result = await self.session.execute(
            select(TaskModel).where(TaskModel.id == task.id)
        )
        model = result.scalar_one()
        model.status = task.status.value
        await self.session.commit()
        await self.session.refresh(model)
        return self._to_entity(model)

    def _to_entity(self, model: TaskModel) -> Task:
        return Task(
            id=model.id,
            policy_id=model.policy_id,
            title=model.title,
            description=model.description or "",
            due_date=model.due_date,
            status=TaskStatus(model.status),
            task_type=TaskType(model.task_type),
            created_at=model.created_at,
        )
