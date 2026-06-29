# State Machines

## Task States

The task state machine governs the lifecycle of every executable task.

```
                 +---> assigned --> in_progress --> review --> approved --> merged --> published
                 |                                                          
                 |                                                          
pending ---------+                                                         
                 |                                                          
                 +---> (cancelled)                                          
                                                                            
                     review --> changes_requested --> in_progress (loop)    
                     review --> rejected (terminal)                         
```

### State Definitions

| State | Description |
|---|---|
| `pending` | Task created but not yet ready for assignment. Waiting on dependencies or planning. |
| `assigned` | Task has been queued and assigned to an agent type. |
| `in_progress` | Agent is actively executing the task. |
| `review` | Artifact submitted; awaiting review. |
| `changes_requested` | Reviewer requested changes; task returns to execution. |
| `approved` | Review criteria met; artifact approved for merge. |
| `rejected` | Review criteria not met; task is discarded (terminal). |
| `merged` | Artifact committed to the repository. |
| `published` | Artifact published to documentation/code paths. |

### Transitions

| Trigger | From | To | Guard | Side Effect |
|---|---|---|---|---|
| `plan` | pending | assigned | All dependencies are complete. | TaskAssigned event published. |
| `execute` | assigned | in_progress | Agent is available and accepted the task. | Agent execution begins. |
| `submit` | in_progress | review | Artifacts are produced and validated. | TaskExecuted event published. |
| `request_changes` | review | changes_requested | Review found deficiencies. | Review feedback recorded. |
| `retry` | changes_requested | in_progress | Retry count is below 3. | Task re-queued for execution. |
| `approve` | review | approved | All acceptance criteria met. | ArtifactProduced event published. |
| `reject` | review | rejected | Acceptance criteria cannot be met. | Task discarded. |
| `merge` | approved | merged | Artifact passes merge validation. | Git commit created. |
| `publish` | merged | published | Documentation regeneration completes. | GraphUpdated event published. |

### Guards

- `plan` guard: All `dependencies` of the task must be in `approved`, `merged`, or `published` state.
- `submit` guard: Artifact must have non-empty content and valid schema.
- `approve` guard: All `acceptance_criteria` must be satisfied. Reviewer must match the task's `reviewer` field.
- `reject` guard: Review must explicitly fail acceptance criteria.
- `merge` guard: No merge conflicts. Git working tree must be clean.

## Approval States

| State | Description |
|---|---|
| `pending_review` | Artifact submitted, awaiting reviewer action. |
| `changes_requested` | Reviewer requested modifications. |
| `approved` | Artifact approved for merge. |
| `cancelled` | Review cancelled (task rejected or superseded). |

### Transitions

| Trigger | From | To | Guard |
|---|---|---|---|
| `start_review` | pending_review | pending_review | Reviewer assigned. |
| `request_changes` | pending_review | changes_requested | Deficiencies found. |
| `approve` | pending_review | approved | All criteria met. |
| `cancel` | pending_review, changes_requested | cancelled | Task terminated upstream. |

## Pipeline States

The pipeline as a whole transitions through high-level states:

| State | Description |
|---|---|
| `idle` | Awaiting input. |
| `ingesting` | Repository ingestion in progress. |
| `building_graph` | Knowledge graph construction in progress. |
| `compiling` | SynthScript compilation in progress. |
| `generating_plans` | Planning document generation in progress. |
| `building_execution_graph` | Execution graph construction in progress. |
| `executing` | Tasks are being dispatched and executed. |
| `reviewing` | Tasks are under review. |
| `merging` | Approved artifacts are being committed. |
| `updating_graph` | Knowledge graph update in progress. |
| `complete` | Pipeline finished successfully. |
| `failed` | Pipeline terminated due to unrecoverable error. |

See [event_flow.md](event_flow.md) for the events that drive pipeline state transitions.
