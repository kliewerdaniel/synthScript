# Task Model

A Task is the atomic unit of work in the SpecWeave AgentRQ system. Tasks are created by the SpecWeave compiler, dispatched by AgentRQ, executed by agents, reviewed by personas, and their results feed back into the knowledge graph.

## Task Fields

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | UUIDv7 | Yes | Globally unique identifier |
| `title` | string | Yes | Short human-readable name |
| `description` | string | Yes | Detailed description of the work to be done |
| `type` | enum | Yes | Category of task (see below) |
| `status` | enum | Yes | Current lifecycle status |
| `assignee` | UUID | No | Agent or Persona node ID |
| `dependencies` | UUID[] | No | Task IDs that must be completed first |
| `acceptance_criteria` | string[] | No | Pass/fail conditions for review |
| `artifacts` | UUID[] | No | Document node IDs produced by this task |
| `requirement_id` | UUID | No | Source Requirement node ID |
| `milestone` | string | No | Milestone identifier |
| `priority` | enum | No | `critical`, `high`, `medium`, `low` |
| `execution_attempts` | integer | No | Number of times execution has been attempted |
| `max_retries` | integer | No | Maximum allowed retries (default: 3) |
| `timeout_seconds` | integer | No | Max wall-clock time for execution |
| `created_at` | ISO-8601 | Yes | Creation timestamp |
| `updated_at` | ISO-8601 | Yes | Last modification timestamp |

### Task Types

| Type | Description |
|---|---|
| `feature` | Implement a new feature |
| `bugfix` | Fix a defect |
| `research` | Investigate and report findings |
| `documentation` | Write or update documentation |
| `review` | Review another task's output |
| `chore` | Maintenance or infrastructure work |

## Task Lifecycle

```
         +---> pending
         |         |
         |         v
         |     assigned
         |         |
         |         v
         |   in_progress
         |         |
         |         v
         |      review <----+
         |      /   \       |
         |     v     v      |
         |  approved rejected|
         |     |      |     |
         |     v      |     |
         |  merged <--+     |
         |     |            |
         |     v            |
         |  published       |
         |     |            |
         +-----+------------+
               |
               v
           (terminal)
```

### Status Definitions

| Status | Description |
|---|---|
| `pending` | Created but not yet ready for assignment (waiting on dependencies) |
| `assigned` | Assigned to an agent, not yet started |
| `in_progress` | Agent is actively working on the task |
| `review` | Work is submitted and awaiting review |
| `approved` | Reviewer has approved the output |
| `rejected` | Reviewer has rejected the output; return to `assigned` or `in_progress` |
| `merged` | Output has been merged into the repository |
| `published` | Artifacts are published and the knowledge graph has been updated |

### Transitions

A status transition is valid only if it follows the lifecycle graph above. Invalid transitions (e.g., `pending` to `approved`) must be rejected. Each transition is recorded in the task's audit log (stored in `metadata`).

## Dependency Resolution

1. A task with `dependencies` cannot transition to `assigned` until all dependencies are in `approved`, `merged`, or `published` state.
2. Dependency cycles are forbidden. The system validates the dependency graph at task creation time.
3. When a dependency is `rejected`, all downstream tasks that depend on it are also set to `pending` and a notification is raised.

## Task Creation

Tasks are created by the SpecWeave compiler during planning document generation. The compiler decomposes requirements (see [graph_nodes.md](graph_nodes.md)) into tasks, setting dependencies based on the `depends_on` relationships in the knowledge graph. Tasks may also be created manually for `bugfix` and `chore` types.

## Artifact Lifecycle

1. An agent begins execution and produces artifacts (files, documents).
2. On completion, the agent records artifact references in the `artifacts` field.
3. During review, the reviewer evaluates artifacts against acceptance criteria.
4. On approval, artifacts are linked to the task via `generated_from` edges (see [graph_edges.md](graph_edges.md)).
5. On merge, artifacts are committed to the repository.
6. On publish, artifacts are fed back into the knowledge graph via `updates` edges.

## Cross-References

- Task nodes in the knowledge graph are defined in [graph_nodes.md](graph_nodes.md)
- Task dependencies use `depends_on` edges; see [graph_edges.md](graph_edges.md)
- Task assignment uses `assigned_to` edges; see [graph_edges.md](graph_edges.md)
- Task review uses `reviewed_by` edges and follows the workflow in [approval_model.md](approval_model.md)
- Task execution is managed by the execution model in [execution_model.md](execution_model.md)
- Workspaces contain tasks; see [workspace_model.md](workspace_model.md)
- Personas define who can be assigned tasks; see [persona_model.md](persona_model.md)
