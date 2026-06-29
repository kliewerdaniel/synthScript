from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import UUID, uuid4

from src.models.enums import TaskType, TaskState


@dataclass
class Task:
    id: UUID = field(default_factory=uuid4)
    title: str = ""
    description: str = ""
    type: TaskType = TaskType.FEATURE
    status: TaskState = TaskState.PENDING
    assignee: UUID | None = None
    dependencies: list[UUID] = field(default_factory=list)
    acceptance_criteria: list[str] = field(default_factory=list)
    artifacts: list[UUID] = field(default_factory=list)
    requirement_id: UUID | None = None
    milestone: str | None = None
    priority: str = "medium"
    execution_attempts: int = 0
    max_retries: int = 3
    timeout_seconds: int = 600
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    metadata: dict[str, Any] = field(default_factory=dict)
