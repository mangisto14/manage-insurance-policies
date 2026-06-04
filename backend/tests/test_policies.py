from datetime import date, datetime, timezone
from decimal import Decimal
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from app.api.schemas import PolicyCreate, PolicyUpdate
from app.application.policy_service import PolicyService
from app.domain.entities import Policy, PolicyStatus, PolicyType


def make_policy(**kwargs) -> Policy:
    defaults = dict(
        id=uuid4(),
        name="ביטוח רכב",
        policy_number="POL-001",
        policy_type=PolicyType.CAR,
        insurer="מגדל",
        renewal_date=date(2026, 9, 15),
        premium_amount=Decimal("1200.00"),
        status=PolicyStatus.ACTIVE,
        created_at=datetime.now(tz=timezone.utc),
        updated_at=datetime.now(tz=timezone.utc),
    )
    return Policy(**{**defaults, **kwargs})


@pytest.mark.asyncio
async def test_list_policies_empty(mock_policy_repo: AsyncMock) -> None:
    mock_policy_repo.get_all.return_value = []
    service = PolicyService(mock_policy_repo)

    result = await service.list_policies()

    assert result == []
    mock_policy_repo.get_all.assert_called_once()


@pytest.mark.asyncio
async def test_create_policy(mock_policy_repo: AsyncMock) -> None:
    policy = make_policy()
    mock_policy_repo.create.return_value = policy

    service = PolicyService(mock_policy_repo)
    data = PolicyCreate(
        name=policy.name,
        policy_number=policy.policy_number,
        policy_type=policy.policy_type,
        insurer=policy.insurer,
        renewal_date=policy.renewal_date,
        premium_amount=policy.premium_amount,
    )
    result = await service.create_policy(data)

    assert result.name == "ביטוח רכב"
    assert result.policy_type == PolicyType.CAR
    mock_policy_repo.create.assert_called_once()


@pytest.mark.asyncio
async def test_get_policy_not_found(mock_policy_repo: AsyncMock) -> None:
    mock_policy_repo.get_by_id.return_value = None
    service = PolicyService(mock_policy_repo)

    result = await service.get_policy(uuid4())

    assert result is None


@pytest.mark.asyncio
async def test_update_policy(mock_policy_repo: AsyncMock) -> None:
    policy = make_policy()
    updated = make_policy(name="ביטוח בריאות", id=policy.id)
    mock_policy_repo.get_by_id.return_value = policy
    mock_policy_repo.update.return_value = updated

    service = PolicyService(mock_policy_repo)
    result = await service.update_policy(policy.id, PolicyUpdate(name="ביטוח בריאות"))

    assert result is not None
    mock_policy_repo.update.assert_called_once()


@pytest.mark.asyncio
async def test_delete_policy_not_found(mock_policy_repo: AsyncMock) -> None:
    mock_policy_repo.get_by_id.return_value = None
    service = PolicyService(mock_policy_repo)

    result = await service.delete_policy(uuid4())

    assert result is False


@pytest.mark.asyncio
async def test_delete_policy_success(mock_policy_repo: AsyncMock) -> None:
    policy = make_policy()
    mock_policy_repo.get_by_id.return_value = policy
    mock_policy_repo.delete.return_value = None

    service = PolicyService(mock_policy_repo)
    result = await service.delete_policy(policy.id)

    assert result is True
    mock_policy_repo.delete.assert_called_once_with(policy.id)
