from __future__ import annotations

from uuid import UUID

from src.models.enums import TaskType, RequirementCategory, RequirementPriority
from src.models.execution import ExecutionGraph, DepEdge, Gate
from src.models.plan import SpecWeavePlan, Phase
from src.models.task import Task


class ExecutionGraphBuilder:
    def __init__(self):
        self._tasks: list[Task] = []
        self._edges: list[DepEdge] = []

    def build(self, plan: SpecWeavePlan) -> ExecutionGraph:
        self._tasks = []
        self._edges = []

        all_tasks: list[Task] = []
        all_edges: list[DepEdge] = []
        all_gates: list[Gate] = []
        previous_phase_tasks: list[Task] = []

        for phase_index, phase in enumerate(plan.phases):
            phase_tasks = self._decompose_phase(phase, phase_index, plan)
            gate = Gate(
                name=f"Phase {phase_index + 1} Gate",
                description=f"Approval checkpoint after completing Phase {phase_index + 1}: {phase.name}",
                task_ids=[t.id for t in phase_tasks],
                required_approvals=1,
            )

            phase_edges = self._resolve_dependencies(phase_tasks, previous_phase_tasks)

            all_tasks.extend(phase_tasks)
            all_edges.extend(phase_edges)
            all_gates.append(gate)
            previous_phase_tasks = phase_tasks

        return ExecutionGraph(
            plan_id=plan.id,
            nodes=all_tasks,
            edges=all_edges,
            gates=all_gates,
            status="building",
        )

    def _decompose_phase(self, phase: Phase, phase_index: int, plan: SpecWeavePlan) -> list[Task]:
        tasks: list[Task] = []

        open_questions = plan.metadata.get("open_questions", {}).get(str(phase.id), [])
        for idx, question in enumerate(open_questions):
            task = Task(
                title=f"Research: {question[:80]}",
                description=question,
                type=TaskType.RESEARCH,
                milestone=phase.name,
                priority="medium",
                metadata={"phase_index": phase_index, "type": "research"},
            )
            tasks.append(task)

        phase_reqs = [r for r in plan.requirements if r.id in phase.requirements]

        for req in phase_reqs:
            impl_task = Task(
                title=req.title,
                description=req.description,
                type=self._task_type_for_category(req.category),
                requirement_id=req.id,
                milestone=phase.name,
                priority=req.priority.value,
                acceptance_criteria=[req.description] if req.description else [],
                metadata={"phase_index": phase_index, "type": "implementation"},
            )
            tasks.append(impl_task)

            review_task = Task(
                title=f"Review: {req.title}",
                description=f"Review implementation of {req.title} against acceptance criteria.",
                type=TaskType.REVIEW,
                requirement_id=req.id,
                milestone=phase.name,
                priority=req.priority.value,
                metadata={"phase_index": phase_index, "type": "review", "implementation_task_id": str(impl_task.id)},
            )
            tasks.append(review_task)

        doc_task = Task(
            title=f"Documentation: {phase.name}",
            description=f"Generate documentation artifacts for {phase.name}.",
            type=TaskType.DOCUMENTATION,
            milestone=phase.name,
            priority="medium",
            metadata={"phase_index": phase_index, "type": "documentation"},
        )
        tasks.append(doc_task)

        return tasks

    def _resolve_dependencies(self, phase_tasks: list[Task], previous_tasks: list[Task]) -> list[DepEdge]:
        edges: list[DepEdge] = []

        task_map: dict[str, list[Task]] = {}
        for t in phase_tasks:
            dtype = t.metadata.get("type", "")
            task_map.setdefault(dtype, []).append(t)

        impl_tasks = task_map.get("implementation", [])
        review_tasks = task_map.get("review", [])
        doc_tasks = task_map.get("documentation", [])
        research_tasks = task_map.get("research", [])

        for review in review_tasks:
            impl_id_str = review.metadata.get("implementation_task_id", "")
            if impl_id_str:
                impl_uuid = UUID(impl_id_str)
                edges.append(DepEdge(source_id=impl_uuid, target_id=review.id, type="depends_on"))
                review.dependencies.append(impl_uuid)

        for doc in doc_tasks:
            for impl in impl_tasks:
                edges.append(DepEdge(source_id=impl.id, target_id=doc.id, type="depends_on"))
                doc.dependencies.append(impl.id)

        for review in review_tasks:
            for doc in doc_tasks:
                edges.append(DepEdge(source_id=review.id, target_id=doc.id, type="depends_on"))
                doc.dependencies.append(review.id)

        if previous_tasks:
            for task in phase_tasks:
                for prev in previous_tasks:
                    edges.append(DepEdge(source_id=prev.id, target_id=task.id, type="depends_on"))
                    task.dependencies.append(prev.id)

        return edges

    @staticmethod
    def _task_type_for_category(category: RequirementCategory) -> TaskType:
        mapping = {
            RequirementCategory.FUNCTIONAL: TaskType.FEATURE,
            RequirementCategory.NONFUNCTIONAL: TaskType.CHORE,
            RequirementCategory.PERFORMANCE: TaskType.CHORE,
            RequirementCategory.SECURITY: TaskType.CHORE,
        }
        return mapping.get(category, TaskType.FEATURE)
