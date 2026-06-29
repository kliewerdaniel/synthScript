from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from uuid import UUID, uuid4

from src.models.task import Task


@dataclass
class DepEdge:
    source_id: UUID
    target_id: UUID
    type: str = "depends_on"
    weight: float = 1.0


@dataclass
class Gate:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    description: str = ""
    task_ids: list[UUID] = field(default_factory=list)
    required_approvals: int = 1


@dataclass
class ExecutionGraph:
    id: UUID = field(default_factory=uuid4)
    plan_id: UUID = field(default_factory=uuid4)
    nodes: list[Task] = field(default_factory=list)
    edges: list[DepEdge] = field(default_factory=list)
    gates: list[Gate] = field(default_factory=list)
    status: str = "idle"
    metadata: dict[str, Any] = field(default_factory=dict)
