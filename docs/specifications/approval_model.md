# Approval Model

The approval model defines the workflow by which task outputs and milestone deliverables are reviewed, accepted, or rejected. It implements a human-in-the-loop gate for production changes and supports automated review for lower-risk work.

## Approval Workflow Steps

The workflow applies to individual tasks and to milestone-level deliverables. Each step is described below.

### 1. Submit for Review

When an agent completes a task (see [task_model.md](task_model.md)), it transitions the task status from `in_progress` to `review`. The system:

1. Attaches all produced artifacts to the task's `artifacts` field.
2. Creates a `reviewed_by` edge (see [graph_edges.md](graph_edges.md)) from the task to the reviewer persona.
3. Sets `properties.outcome` to `pending`.
4. Advances the task status to `review`.

### 2. Notify Reviewer

The system notifies the reviewer via the configured notification channel (workspace `config.notifications`). The notification includes:

- Task title and description
- Link to artifacts
- Acceptance criteria
- Review deadline (configurable, default 24 hours)
- Link to the approval interface

### 3. Review

The reviewer evaluates the task output against the persona's `review_criteria` (see [persona_model.md](persona_model.md)) and the task's `acceptance_criteria`. The reviewer may:

- **Approve** -- Output meets all criteria.
- **Reject** -- Output fails one or more criteria; provide a reason.
- **Request Changes** -- Output is close but needs specific revisions; provide feedback.

The reviewer records the decision by updating the `reviewed_by` edge's `properties.outcome`.

### 4. Handle Feedback

| Outcome | Action |
|---|---|
| `approved` | Proceed to final approval |
| `rejected` | Task status reverts to `assigned`; `execution_attempts` is NOT reset; agent reworks the output |
| `changes_requested` | Task status reverts to `in_progress`; agent incorporates feedback and re-submits |

If `execution_attempts` exceeds `max_retries` after a rejection, the task transitions to `rejected` permanently. A workspace owner must manually intervene to reset it.

### 5. Final Approval

For tasks that require human-in-the-loop (see below), a human reviewer must confirm the approval. The human reviews the same artifacts and criteria and issues a second `reviewed_by` edge with `outcome: approved` and `reviewer_type: human`.

For automated tasks, the initial approval is final.

### 6. Merge

On final approval:

1. Artifacts are committed to the repository via `git commit`.
2. The task status transitions to `merged`.
3. The `updates` edges (see [graph_edges.md](graph_edges.md)) are created to feed artifacts back into the knowledge graph.

### 7. Publish

After merge:

1. The knowledge graph is updated with new nodes and edges derived from the artifacts.
2. The task status transitions to `published`.
3. Downstream tasks whose dependencies are now satisfied enter the queue.

## Approval Gates

### Task-Level Gate

Every task whose `type` is `feature`, `bugfix`, or `documentation` must pass through the full approval workflow before merging. Tasks of type `chore` may skip review if `workspace.config.auto_merge` is `true`.

### Milestone-Level Gate

A milestone is a named set of tasks (identified by the task `milestone` field). A milestone is considered complete when:

1. All tasks in the milestone are in `merged` or `published` state.
2. A milestone review document has been generated and approved.
3. A human reviewer has signed off on the milestone as a whole.

Milestone approval is recorded as a `reviewed_by` edge from the milestone review document to the human reviewer.

## Human-in-the-Loop

Human-in-the-loop is required when:

1. `workspace.config.require_human_approval` is `true` (the default).
2. The task modifies production configuration, deployment scripts, or security-sensitive files.
3. The task is part of a release milestone.
4. The task's `priority` is `critical`.

Human-in-the-loop approval is a blocking gate: the task cannot progress to `merged` until a human `reviewed_by` edge with `outcome: approved` exists. Human reviewers are defined in the workspace config under `config.human_reviewers`.

## Audit Trail

Every approval event is recorded in:

- The `reviewed_by` edge history (revisions preserve previous outcomes).
- The task's `metadata.audit_log`, a list of entries:
  ```json
  {
    "timestamp": "2025-06-01T12:00:00Z",
    "action": "review",
    "actor": "reviewer-alpha",
    "outcome": "changes_requested",
    "comments": "Add edge case documentation"
  }
  ```
- The workspace state's `approval_history`.

## Cross-References

- Task lifecycle and status transitions are in [task_model.md](task_model.md)
- The `reviewed_by` edge type is defined in [graph_edges.md](graph_edges.md)
- Review criteria are defined per persona in [persona_model.md](persona_model.md)
- Notification channels are configured in [workspace_model.md](workspace_model.md)
- Merge and publish steps integrate with the execution model in [execution_model.md](execution_model.md)
- Artifact feedback into the knowledge graph uses `updates` edges; see [graph_edges.md](graph_edges.md)
