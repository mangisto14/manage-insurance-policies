from datetime import datetime, timezone
from unittest.mock import AsyncMock, patch
from uuid import uuid4

import pytest

from app.application.analysis_service import AnalysisService
from app.domain.entities import Analysis
from app.infrastructure.ai_agent import PolicyAnalysisResult, TaskSuggestion


def make_analysis(**kwargs) -> Analysis:
    defaults = dict(
        id=uuid4(),
        policy_id=uuid4(),
        raw_text="פוליסת ביטוח רכב",
        result_json={"policy_type": "ביטוח רכב", "recommendations": []},
        analyzed_at=datetime.now(tz=timezone.utc),
    )
    return Analysis(**{**defaults, **kwargs})


@pytest.mark.asyncio
async def test_get_analyses_empty(mock_analysis_repo: AsyncMock, mock_task_repo: AsyncMock) -> None:
    policy_id = uuid4()
    mock_analysis_repo.get_by_policy.return_value = []
    service = AnalysisService(mock_analysis_repo, mock_task_repo)

    result = await service.get_analyses(policy_id)

    assert result == []
    mock_analysis_repo.get_by_policy.assert_called_once_with(policy_id)


@pytest.mark.asyncio
async def test_analyze_policy_creates_tasks(
    mock_analysis_repo: AsyncMock, mock_task_repo: AsyncMock
) -> None:
    policy_id = uuid4()
    ai_result = PolicyAnalysisResult(
        policy_type="ביטוח רכב",
        renewal_date="2026-09-15",
        coverage_summary="כיסוי מקיף",
        potential_duplicates=[],
        recommendations=["בדוק כפל ביטוח"],
        generated_tasks=[
            TaskSuggestion(
                title="חדש פוליסה",
                description="הפוליסה מתחדשת בעוד 30 ימים",
                task_type="renewal",
            )
        ],
    )
    saved_analysis = make_analysis(policy_id=policy_id)
    mock_analysis_repo.create.return_value = saved_analysis
    mock_task_repo.create.return_value = AsyncMock()

    service = AnalysisService(mock_analysis_repo, mock_task_repo)

    with patch(
        "app.application.analysis_service.run_analysis", return_value=ai_result
    ):
        result = await service.analyze_policy(policy_id, "פוליסת ביטוח רכב")

    assert result == saved_analysis
    mock_analysis_repo.create.assert_called_once()
    mock_task_repo.create.assert_called_once()
