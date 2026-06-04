import pytest
from unittest.mock import AsyncMock


@pytest.fixture
def mock_policy_repo() -> AsyncMock:
    return AsyncMock()


@pytest.fixture
def mock_task_repo() -> AsyncMock:
    return AsyncMock()


@pytest.fixture
def mock_analysis_repo() -> AsyncMock:
    return AsyncMock()


@pytest.fixture
def mock_document_repo() -> AsyncMock:
    return AsyncMock()
