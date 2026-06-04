import os
from datetime import date
from typing import Optional

from pydantic import BaseModel
from pydantic_ai import Agent


class TaskSuggestion(BaseModel):
    title: str
    description: str
    task_type: str
    due_date: Optional[date] = None


class PolicyAnalysisResult(BaseModel):
    policy_type: str
    renewal_date: Optional[str] = None
    coverage_summary: str
    potential_duplicates: list[str]
    recommendations: list[str]
    generated_tasks: list[TaskSuggestion]


_agent: Agent[None, PolicyAnalysisResult] = Agent(
    model=os.getenv("OPENAI_MODEL", "openai:gpt-4o-mini"),
    result_type=PolicyAnalysisResult,
    system_prompt=(
        "You are an expert Israeli insurance analyst. "
        "Analyze the provided insurance policy text and extract structured information. "
        "Always respond in Hebrew. "
        "Extract: policy type, renewal date (ISO format YYYY-MM-DD if found), "
        "a brief coverage summary, potential duplicate coverages, "
        "actionable recommendations for the policyholder, "
        "and suggested follow-up tasks. "
        "Task types must be one of: renewal, review, followup."
    ),
)


async def run_analysis(policy_text: str) -> PolicyAnalysisResult:
    result = await _agent.run(policy_text)
    return result.data
