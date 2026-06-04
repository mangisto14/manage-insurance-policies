from abc import ABC, abstractmethod
from uuid import UUID

from app.domain.entities import Analysis, Document, Policy, Task


class PolicyRepository(ABC):
    @abstractmethod
    async def get_all(self) -> list[Policy]: ...

    @abstractmethod
    async def get_by_id(self, policy_id: UUID) -> Policy | None: ...

    @abstractmethod
    async def create(self, policy: Policy) -> Policy: ...

    @abstractmethod
    async def update(self, policy: Policy) -> Policy: ...

    @abstractmethod
    async def delete(self, policy_id: UUID) -> None: ...


class DocumentRepository(ABC):
    @abstractmethod
    async def get_by_id(self, document_id: UUID) -> Document | None: ...

    @abstractmethod
    async def get_by_policy(self, policy_id: UUID) -> list[Document]: ...

    @abstractmethod
    async def create(self, document: Document) -> Document: ...


class AnalysisRepository(ABC):
    @abstractmethod
    async def get_by_policy(self, policy_id: UUID) -> list[Analysis]: ...

    @abstractmethod
    async def create(self, analysis: Analysis) -> Analysis: ...


class TaskRepository(ABC):
    @abstractmethod
    async def get_all(self) -> list[Task]: ...

    @abstractmethod
    async def get_by_id(self, task_id: UUID) -> Task | None: ...

    @abstractmethod
    async def get_by_policy(self, policy_id: UUID) -> list[Task]: ...

    @abstractmethod
    async def create(self, task: Task) -> Task: ...

    @abstractmethod
    async def update(self, task: Task) -> Task: ...
