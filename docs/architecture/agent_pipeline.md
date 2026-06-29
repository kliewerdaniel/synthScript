# Agent Pipeline

The agent pipeline decomposes specifications into tasks, routes them to the appropriate agents, and manages execution through review gates.

## Pipeline Flow

```
SpecWeave Plan --> Task Decomposition --> Queue Routing --> Agent Assignment --> Execution --> Review --> Approval --> Artifact
```

## Agent Types

| Agent | Responsibility | Task Types |
|---|---|---|
| Architect | Design system architecture, define component boundaries, select technologies. | Architecture decisions, technology selection, system design documents. |
| Planner | Decompose specifications into actionable plans, define milestones, estimate effort. | Planning documents, phase definitions, risk analysis. |
| Developer | Implement code artifacts from specifications. | Code generation, implementation, unit tests. |
| Reviewer | Review artifacts against acceptance criteria, provide feedback. | Code review, specification review, document review. |
| Documentation | Generate and maintain documentation. | README, API docs, user guides, architecture docs. |
| Researcher | Gather information, analyze alternatives, produce research notes. | Research notes, feasibility analysis, comparison reports. |
| Editor | Polish and refine content for clarity, consistency, and style. | Document editing, proofreading, formatting. |
| SEO | Optimize content for search and discoverability. | Keyword analysis, metadata generation, content structuring. |

## Task Routing

Tasks are routed to agents based on:

1. **Task type**: Each task declares a required capability (e.g., `implementation`, `review`, `research`).
2. **Agent capability registration**: Agents register their capabilities with the Agent Manager.
3. **Load balancing**: Tasks are distributed across available agents of the same type.
4. **Dependency ordering**: Tasks blocked by incomplete dependencies are held in queue until dependencies resolve.

## Parallel Execution

Tasks without interdependencies execute in parallel. The execution graph is a DAG, so the scheduler identifies independent tasks at each level and dispatches them simultaneously.

```
Level 0: [T1 (architect)]  [T2 (planner)]       -- parallel
Level 1: [T3 (developer, depends_on T1, T2)]     -- sequential after T1, T2
Level 2: [T4 (reviewer, depends_on T3)]          -- sequential after T3
```

## Review Gates

Every task that produces an artifact passes through a review gate before the artifact is accepted:

- **Automatic review**: Structured checks (format validation, schema compliance, required fields present).
- **Agent review**: A reviewer agent evaluates the artifact against acceptance criteria.
- **Human review**: For critical tasks, a human must sign off. This is configured per task type.

Review results:
- **Approved**: Artifact proceeds to merge.
- **Changes requested**: Task is returned to Execution for revision.
- **Rejected**: Task is discarded; a new task may be created.

## Retry and Failure Recovery

- **Retry**: Failed tasks are retried up to 3 times with exponential backoff.
- **Escalation**: After exhausting retries, the task is escalated to human intervention.
- **Audit trail**: All execution attempts are recorded in the AgentRQ audit log.

## Related Documentation

- Agent definitions: docs/agents/ (one file per agent type).
- Persona definitions: docs/personas/ (responsibilities, tools, criteria).
- Task lifecycle: [state_machine.md](state_machine.md).
- Task and Artifact data structures: [data_model.md](data_model.md).
