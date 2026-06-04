from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.api.schemas import PolicyCreate, PolicyUpdate
from app.domain.entities import Policy
from app.domain.interfaces import PolicyRepository


class PolicyService:
    def __init__(self, repo: PolicyRepository) -> None:
        self.repo = repo

    async def list_policies(self) -> list[Policy]:
        return await self.repo.get_all()

    async def get_policy(self, policy_id: UUID) -> Policy | None:
        return await self.repo.get_by_id(policy_id)

    async def create_policy(self, data: PolicyCreate) -> Policy:
        now = datetime.now(tz=timezone.utc)
        policy = Policy(
            id=uuid4(),
            name=data.name,
            policy_number=data.policy_number,
            policy_type=data.policy_type,
            insurer=data.insurer,
            renewal_date=data.renewal_date,
            premium_amount=data.premium_amount,
            status=data.status,
            created_at=now,
            updated_at=now,
        )
        return await self.repo.create(policy)

    async def update_policy(self, policy_id: UUID, data: PolicyUpdate) -> Policy | None:
        policy = await self.repo.get_by_id(policy_id)
        if not policy:
            return None
        if data.name is not None:
            policy.name = data.name
        if data.insurer is not None:
            policy.insurer = data.insurer
        if data.renewal_date is not None:
            policy.renewal_date = data.renewal_date
        if data.premium_amount is not None:
            policy.premium_amount = data.premium_amount
        if data.status is not None:
            policy.status = data.status
        policy.updated_at = datetime.now(tz=timezone.utc)
        return await self.repo.update(policy)

    async def delete_policy(self, policy_id: UUID) -> bool:
        policy = await self.repo.get_by_id(policy_id)
        if not policy:
            return False
        await self.repo.delete(policy_id)
        return True
