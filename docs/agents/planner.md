# Planner Agent

The Planner Agent decomposes specifications and architecture documents into actionable tasks, ordered by dependency, with assigned priority and effort estimates.

## Responsibilities

- Decompose specifications into discrete tasks
- Order tasks by dependency
- Estimate effort for each task
- Assign priority levels
- Generate execution plans
- Identify blockers and risks
- Define milestones

## Inputs

- Architecture documents (from [Architect Agent](architect.md))
- Specifications (from [Researcher Agent](researcher.md) or external sources)

## Outputs

- Planning documents
- Task definitions
- Milestones (consumed by [Developer Agent](developer.md))

## Review Criteria

- Dependency correctness: task ordering respects all dependencies
- Feasibility: tasks are achievable within estimated effort
- Resource allocation: work is balanced and realistic

## See Also

- [Architect Agent](architect.md) provides the system design
- [Developer Agent](developer.md) executes planned tasks
- [Researcher Agent](researcher.md) informs feasibility and risk
