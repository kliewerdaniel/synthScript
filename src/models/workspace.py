from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import UUID, uuid4

from src.models.enums import WorkspaceStatus


@dataclass
class Workspace:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    description: str = ""
    graph_id: UUID = field(default_factory=uuid4)
    agent_registry: dict[str, Any] = field(default_factory=dict)
    queue: list[UUID] = field(default_factory=list)
    config: dict[str, Any] = field(default_factory=dict)
    status: WorkspaceStatus = WorkspaceStatus.ACTIVE
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
