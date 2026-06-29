# Execution Graph

The execution graph is a directed acyclic graph (DAG) that encodes the full work plan. Every node is a Task; every edge represents a dependency, block, assignment, or review relationship.

## Lifecycle Stages

```
Planning --> Assignment --> Execution --> Review --> Approval --> Merge --> Publication --> Knowledge Update
```

### Stage Descriptions

| Stage | Description |
|---|---|
| Planning | Tasks are defined with requirements, acceptance criteria, and dependencies. All planning documents must exist before a task enters this stage. |
| Assignment | Tasks are queued and assigned to the appropriate agent type based on capability routing. |
| Execution | The assigned agent performs the work via LLM invocation. Results are captured as artifacts. |
| Review | Artifacts are reviewed by a reviewer agent or human. Deficiencies trigger a rejection back to Execution. |
| Approval | Reviewed artifacts receive final approval. Approval may be automatic (passing review criteria) or manual (human sign-off). |
| Merge | Approved artifacts are committed to the repository. |
| Publication | Merged artifacts are published to the appropriate documentation or code paths. |
| Knowledge Update | The knowledge graph is updated with new nodes and relationships derived from the artifacts. |

## Node Types

- **Task Node**: A single unit of work. Contains description, acceptance criteria, assigned agent, status, dependencies, and produced artifacts.
- **Milestone Node**: A synchronization point that aggregates multiple task completions. All predecessor tasks must complete before a milestone is considered reached.
- **Gate Node**: A review or approval checkpoint. Blocks downstream tasks until the gate passes.

## Edge Types

| Edge | Meaning |
|---|---|
| `depends_on` | Source task cannot start until target task is complete. |
| `blocks` | Source task blocks target task from execution. |
| `assigned_to` | Connects a task to its assigned agent type. |
| `reviewed_by` | Connects a task to its reviewer agent type. |

## Transitions

Each task transitions through states defined by the state machine. See [state_machine.md](state_machine.md) for the full state specification, including guards and side effects.

Transition triggers:

- `plan` -- from pending to assigned after planning documents are ready.
- `execute` -- from assigned to in_progress when an agent picks up the task.
- `submit` -- from in_progress to review when the agent produces artifacts.
- `approve` -- from review to approved when acceptance criteria are met.
- `reject` -- from review to assigned (re-execution) when criteria are not met.
- `merge` -- from approved to merged after the artifact is committed.
- `publish` -- from merged to published after documentation is regenerated.
- `update` -- from published to complete after the knowledge graph is updated.

## Execution Graph Example

```
[T1] depends_on [T2]
[T1] assigned_to developer
[T2] assigned_to architect
[T3] depends_on [T1], [T2]
[T3] assigned_to reviewer
[Gate: Approval] blocks [T4]
[T4] assigned_to documentation
```

## Storage

The execution graph is stored as a JSON/YAML file in `execution/graph.json`. Each node and edge is serialized with its current state, and the file is updated transactionally as tasks progress.
