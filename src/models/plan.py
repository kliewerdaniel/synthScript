from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import UUID, uuid4

from src.models.enums import RequirementPriority, RequirementCategory, RequirementStatus


@dataclass
class Milestone:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    description: str = ""
    acceptance_criteria: list[str] = field(default_factory=list)
    target_date: datetime | None = None


@dataclass
class Phase:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    description: str = ""
    order: int = 0
    milestones: list[Milestone] = field(default_factory=list)
    requirements: list[UUID] = field(default_factory=list)


@dataclass
class PlanRequirement:
    id: UUID = field(default_factory=uuid4)
    title: str = ""
    description: str = ""
    priority: RequirementPriority = RequirementPriority.SHOULD
    category: RequirementCategory = RequirementCategory.FUNCTIONAL
    status: RequirementStatus = RequirementStatus.PROPOSED
    specification_id: UUID | None = None


@dataclass
class Risk:
    id: UUID = field(default_factory=uuid4)
    description: str = ""
    likelihood: float = 0.5
    impact: str = "medium"
    mitigation: str = ""
    owner: UUID | None = None


@dataclass
class SpecWeavePlan:
    id: UUID = field(default_factory=uuid4)
    synthscript_id: UUID = field(default_factory=uuid4)
    phases: list[Phase] = field(default_factory=list)
    milestones: list[Milestone] = field(default_factory=list)
    requirements: list[PlanRequirement] = field(default_factory=list)
    risks: list[Risk] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
