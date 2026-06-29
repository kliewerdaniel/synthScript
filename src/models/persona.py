from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import UUID, uuid4


@dataclass
class Persona:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    description: str = ""
    responsibilities: list[str] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)
    graph_visibility: dict[str, Any] = field(default_factory=dict)
    output_formats: list[str] = field(default_factory=list)
    review_criteria: list[str] = field(default_factory=list)
    file_path: str | None = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
