from __future__ import annotations

from collections import defaultdict
from datetime import datetime
from typing import Any
from uuid import UUID

from src.models.enums import RequirementPriority, RequirementCategory, RequirementStatus
from src.models.plan import SpecWeavePlan, Phase, Milestone, PlanRequirement, Risk
from src.models.synthscript import SynthScript, SpecBlock


class SpecWeaveCompiler:
    def compile(self, script: SynthScript) -> SpecWeavePlan:
        spec_blocks: list[SpecBlock] = script.specifications

        requirements_by_category: dict[str, list[SpecBlock]] = defaultdict(list)
        feature_blocks: list[SpecBlock] = []
        spec_blocks_only: list[SpecBlock] = []

        for block in spec_blocks:
            if block.type == "requirement":
                cat = _infer_category(block)
                requirements_by_category[cat].append(block)
            elif block.type == "feature":
                feature_blocks.append(block)
            elif block.type == "specification":
                spec_blocks_only.append(block)

        plan_requirements: list[PlanRequirement] = []
        priority_order: list[RequirementPriority] = [
            RequirementPriority.MUST,
            RequirementPriority.SHOULD,
            RequirementPriority.COULD,
            RequirementPriority.WONT,
        ]

        priority_groups: dict[RequirementPriority, list[SpecBlock]] = defaultdict(list)
        for block in spec_blocks:
            if block.type == "requirement":
                pri = _infer_priority(block)
                priority_groups[pri].append(block)

        for block in spec_blocks:
            if block.type == "requirement":
                pri = _infer_priority(block)
                cat = _infer_category(block)
                pr = PlanRequirement(
                    title=block.title,
                    description=block.body,
                    priority=pri,
                    category=cat,
                    status=RequirementStatus.PROPOSED,
                    specification_id=script.source_graph_id if _refs_any_spec(block, spec_blocks_only) else None,
                )
                plan_requirements.append(pr)

        milestones: list[Milestone] = []
        for fb in feature_blocks:
            milestone = Milestone(
                name=fb.title,
                description=fb.body,
                acceptance_criteria=_extract_criteria(fb),
            )
            milestones.append(milestone)

        phases: list[Phase] = []
        phase_map: dict[RequirementPriority, tuple[str, str]] = {
            RequirementPriority.MUST: ("Phase 1: Core Foundation", "Must-have requirements for initial delivery"),
            RequirementPriority.SHOULD: ("Phase 2: Enhancement", "Should-have requirements for improved capability"),
            RequirementPriority.COULD: ("Phase 3: Stretch Goals", "Nice-to-have requirements"),
            RequirementPriority.WONT: ("Phase 4: Future", "Deprioritised or deferred requirements"),
        }
        for i, pri in enumerate(priority_order):
            blocks_in_phase = priority_groups.get(pri, [])
            if not blocks_in_phase:
                continue
            req_ids: list[UUID] = [
                pr.id for pr in plan_requirements
                if _infer_priority_from_title(pr.title) == pri.value
            ]
            name, desc = phase_map[pri]
            phase = Phase(
                name=name,
                description=desc,
                order=i + 1,
                requirements=req_ids,
            )
            phases.append(phase)

        risks: list[Risk] = []
        for block in spec_blocks:
            deps = _find_dependencies(block)
            for dep in deps:
                risks.append(Risk(
                    description=f"Dependency on {dep}",
                    likelihood=0.4,
                    impact="medium",
                    mitigation=f"Ensure {dep} is completed before this block",
                ))
            open_qs = _find_open_questions(block)
            for q in open_qs:
                risks.append(Risk(
                    description=f"Open question: {q}",
                    likelihood=0.6,
                    impact="medium",
                    mitigation=f"Resolve: {q}",
                ))

        return SpecWeavePlan(
            synthscript_id=script.id,
            phases=phases,
            milestones=milestones,
            requirements=plan_requirements,
            risks=risks,
            metadata={
                "version": "1.0.0",
                "compiled_at": datetime.utcnow().isoformat(),
                "source_graph_id": str(script.source_graph_id),
                "block_count": len(spec_blocks),
            },
        )


def _infer_category(block: SpecBlock) -> RequirementCategory:
    body_lower = (block.title + " " + block.body).lower()
    if any(kw in body_lower for kw in ("security", "auth", "permission", "access control")):
        return RequirementCategory.SECURITY
    if any(kw in body_lower for kw in ("performance", "latency", "throughput", "scalab")):
        return RequirementCategory.PERFORMANCE
    if any(kw in body_lower for kw in ("nonfunctional", "non-functional", "reliability", "availability")):
        return RequirementCategory.NONFUNCTIONAL
    return RequirementCategory.FUNCTIONAL


def _infer_priority(block: SpecBlock) -> RequirementPriority:
    body_lower = (block.title + " " + block.body).lower()
    if any(kw in body_lower for kw in ("must", "critical", "blocker", "required")):
        return RequirementPriority.MUST
    if any(kw in body_lower for kw in ("should", "nice to have")):
        return RequirementPriority.SHOULD
    if any(kw in body_lower for kw in ("could", "optional")):
        return RequirementPriority.COULD
    return RequirementPriority.SHOULD


def _infer_priority_from_title(title: str) -> str:
    return _infer_priority(SpecBlock(title=title)).value


def _refs_any_spec(block: SpecBlock, spec_blocks: list[SpecBlock]) -> bool:
    if not spec_blocks:
        return False
    spec_ids = {s.title for s in spec_blocks}
    for ref in block.references:
        for spec in spec_blocks:
            if spec.title == str(ref) or str(ref) in spec_ids:
                return True
    return False


def _extract_criteria(fb: SpecBlock) -> list[str]:
    lines = fb.body.split("\n")
    criteria = [l.strip().lstrip("- ") for l in lines if l.strip().startswith("-") or l.strip().startswith("*")]
    if not criteria:
        criteria = [f"Complete: {fb.title}"]
    return criteria


def _find_dependencies(block: SpecBlock) -> list[str]:
    deps: list[str] = []
    for line in block.body.split("\n"):
        low = line.strip().lower()
        if low.startswith("depends on") or low.startswith("depends_on") or low.startswith("dependency"):
            dep = line.strip().split(":", 1)[-1].strip()
            if dep:
                deps.append(dep)
    return deps


def _find_open_questions(block: SpecBlock) -> list[str]:
    qs: list[str] = []
    for line in block.body.split("\n"):
        low = line.strip().lower()
        if low.startswith("q:") or low.startswith("question") or low.startswith("?"):
            q = line.strip().split(":", 1)[-1].strip()
            if q:
                qs.append(q)
    return qs
