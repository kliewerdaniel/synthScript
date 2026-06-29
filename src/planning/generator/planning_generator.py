from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any
from uuid import UUID

from src.models.enums import RequirementPriority
from src.models.plan import Phase, PlanRequirement, Risk, SpecWeavePlan
from src.models.synthscript import SynthScript


class PlanningDocumentGenerator:
    def __init__(self, output_dir: str = "docs/planning"):
        self.output_dir = Path(output_dir)
        self._requirements: list[PlanRequirement] = []
        self._phases: list[Phase] = []

    def generate(self, plan: SpecWeavePlan, script: SynthScript | None = None) -> list[str]:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self._requirements = plan.requirements
        self._phases = plan.phases

        paths: list[str] = []

        for i, phase in enumerate(plan.phases):
            doc = self.generate_phase_doc(phase, i)
            filename = f"phase_{i + 1}.md"
            filepath = self.output_dir / filename
            filepath.write_text(doc)
            paths.append(str(filepath))

        mvp_doc = self.generate_mvp_doc(plan)
        mvp_path = self.output_dir / "mvp.md"
        mvp_path.write_text(mvp_doc)
        paths.append(str(mvp_path))

        risks_doc = self.generate_risks_doc(plan)
        risks_path = self.output_dir / "risks.md"
        risks_path.write_text(risks_doc)
        paths.append(str(risks_path))

        return paths

    def generate_phase_doc(self, phase: Phase, index: int) -> str:
        plan_title = f"Phase {index + 1}: {phase.name}"
        lines: list[str] = [
            "---",
            f"title: \"{plan_title}\"",
            f"phase: {index + 1}",
            f"id: \"{phase.id}\"",
            f"generated_at: \"{datetime.utcnow().isoformat()}Z\"",
            "---",
            "",
            f"# {plan_title}",
            "",
            phase.description or "No description provided.",
            "",
        ]

        if phase.milestones:
            lines.append("## Milestones")
            lines.append("")
            for ms in phase.milestones:
                target = ms.target_date.isoformat() if ms.target_date else "TBD"
                lines.append(f"- **{ms.name}** (target: {target})")
                if ms.description:
                    lines.append(f"  - {ms.description}")
            lines.append("")

        lines.append("## Deliverables")
        lines.append("")
        lines.append("| Deliverable | Type | Priority |")
        lines.append("|------------|------|----------|")
        for req_id in phase.requirements:
            req = self._resolve_requirement(req_id)
            if req:
                lines.append(f"| {req.title} | {req.category.value} | {req.priority.value} |")
        lines.append("")

        lines.append("## Acceptance Criteria")
        lines.append("")
        for req_id in phase.requirements:
            req = self._resolve_requirement(req_id)
            if req and req.description:
                lines.append(f"- [ ] {req.title}: {req.description}")
            elif req:
                lines.append(f"- [ ] {req.title}")
        lines.append("")

        lines.append("## Dependencies")
        lines.append("")
        if index == 0:
            lines.append("- None (initial phase)")
        else:
            for dep_idx in range(index):
                prev_phase = self._phases[dep_idx]
                lines.append(f"- Depends on completion of Phase {dep_idx + 1}: {prev_phase.name}")
        lines.append("")

        return "\n".join(lines)

    def generate_mvp_doc(self, plan: SpecWeavePlan) -> str:
        must_reqs = [r for r in plan.requirements if r.priority == RequirementPriority.MUST]
        wont_reqs = [r for r in plan.requirements if r.priority == RequirementPriority.WONT]
        other_reqs = [r for r in plan.requirements if r.priority not in (RequirementPriority.MUST, RequirementPriority.WONT)]

        lines: list[str] = [
            "---",
            f"title: \"MVP Definition\"",
            f"plan_id: \"{plan.id}\"",
            f"generated_at: \"{datetime.utcnow().isoformat()}Z\"",
            "---",
            "",
            "# MVP Definition",
            "",
            "## In Scope",
            "",
        ]
        for req in must_reqs:
            lines.append(f"- [ ] **{req.title}**: {req.description or 'No description.'}")
        lines.append("")
        lines.append("## Should Have (Post-MVP)")
        lines.append("")
        for req in other_reqs:
            lines.append(f"- {req.title}: {req.description or 'No description.'}")
        lines.append("")
        lines.append("## Out of Scope")
        lines.append("")
        for req in wont_reqs:
            lines.append(f"- {req.title}: {req.description or 'No description.'}")
        if not wont_reqs:
            lines.append("- No requirements explicitly marked as out of scope.")
        lines.append("")

        return "\n".join(lines)

    def generate_risks_doc(self, plan: SpecWeavePlan) -> str:
        lines: list[str] = [
            "---",
            f"title: \"Risks & Mitigations\"",
            f"plan_id: \"{plan.id}\"",
            f"generated_at: \"{datetime.utcnow().isoformat()}Z\"",
            "---",
            "",
            "# Risks & Mitigations",
            "",
        ]
        if not plan.risks:
            lines.append("No risks identified.")
            lines.append("")
            return "\n".join(lines)

        lines.append("| Risk | Likelihood | Impact | Mitigation |")
        lines.append("|------|-----------|--------|------------|")
        for r in plan.risks:
            likelihood = f"{r.likelihood:.0%}" if isinstance(r.likelihood, float) else str(r.likelihood)
            lines.append(f"| {r.description} | {likelihood} | {r.impact} | {r.mitigation} |")
        lines.append("")

        return "\n".join(lines)

    def _resolve_requirement(self, req_id: UUID) -> PlanRequirement | None:
        return next(
            (r for r in self._requirements if r.id == req_id),
            None,
        )
