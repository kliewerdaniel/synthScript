from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from uuid import UUID, uuid4


@dataclass
class NodeRef:
    node_id: UUID
    type: str


@dataclass
class EdgeRef:
    edge_id: UUID
    type: str


@dataclass
class SpecBlock:
    type: str = "requirement"
    title: str = ""
    body: str = ""
    references: list[UUID] = field(default_factory=list)


@dataclass
class SynthScript:
    id: UUID = field(default_factory=uuid4)
    source_graph_id: UUID = field(default_factory=uuid4)
    nodes: list[NodeRef] = field(default_factory=list)
    edges: list[EdgeRef] = field(default_factory=list)
    specifications: list[SpecBlock] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
