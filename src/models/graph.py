from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import UUID, uuid4

from src.models.enums import NodeType, EdgeType


@dataclass
class GraphNode:
    id: UUID = field(default_factory=uuid4)
    type: NodeType = NodeType.DOCUMENT
    label: str = ""
    revision: int = 1
    previous_revision: UUID | None = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    deleted_at: datetime | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
    tags: list[str] = field(default_factory=list)
    properties: dict[str, Any] = field(default_factory=dict)


@dataclass
class GraphEdge:
    id: UUID = field(default_factory=uuid4)
    type: EdgeType = EdgeType.REFERENCES
    source_id: UUID = field(default_factory=uuid4)
    target_id: UUID = field(default_factory=uuid4)
    weight: float = 1.0
    properties: dict[str, Any] = field(default_factory=dict)
    revision: int = 1
    created_at: datetime = field(default_factory=datetime.utcnow)
    deleted_at: datetime | None = None
