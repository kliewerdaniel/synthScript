# Execution Model

The execution model governs how tasks are dispatched from the workspace queue (see [workspace_model.md](workspace_model.md)), executed by agents, and tracked through to completion. It is implemented by the AgentRQ integration layer, which reads the execution graph and drives the pipeline.

## Execution Strategies

The workspace `config.execution_strategy` selects the strategy. Each strategy is a different algorithm for pulling tasks from the queue and dispatching them to agents.

### Sequential

Tasks execute one at a time in queue order. A task is dispatched only after the previous task reaches a terminal state (`approved`, `merged`, `published`, or `rejected` with no more retries).

**Use case:** Debugging, demonstration, or when task outputs must be inspected before proceeding.

### Parallel

Up to `config.max_concurrent_tasks` tasks execute simultaneously, regardless of dependencies. The queue is drained in FIFO order up to the concurrency limit.

**Use case:** Independent tasks with no interdependencies.

### Dependency-Graph-Based

The scheduler computes a topological ordering of the task dependency graph (see [task_model.md](task_model.md)). At each tick, it dispatches all tasks whose dependencies are satisfied, up to `config.max_concurrent_tasks`. Tasks whose dependencies are not yet met remain in the queue.

**Use case:** The default and most common strategy. Maximizes throughput while respecting ordering constraints.

## Dispatch Flow

```
1. Scheduler tick (every N seconds, configurable)
2.   Evaluate strategy against queue
3.   Select dispatchable tasks
4.   For each selected task:
5.     Load the task node from the knowledge graph
6.     Check agent availability in the workspace agent registry
7.     Assign task to agent (via assigned_to edge)
8.     Send task payload to agent's LLM provider
9.     Start execution timer
10.  Update task status to in_progress
```

## Timeouts

Each task has a `timeout_seconds` limit. If the agent has not produced output within the limit:

1. The execution is marked as failed.
2. The `execution_attempts` counter is incremented.
3. If `execution_attempts < max_retries`, the task is returned to the queue for re-dispatch.
4. If `max_retries` is exhausted, the task status is set to `rejected` with a reason of `timeout`.

## Retries and Error Handling

| Scenario | Behavior |
|---|---|
| Agent returns invalid output | Reject output, re-queue task, increment attempts |
| Agent crashes mid-execution | Agent sends `error` heartbeat; scheduler re-queues task |
| LLM provider unavailable | Wait 30s, retry up to 3 times, then fail with `provider_unavailable` |
| Graph backend write failure | Retry with exponential backoff (1s, 2s, 4s, 8s), then fail |
| Dependency fails | Downstream tasks stay `pending`; notification sent to workspace owner |

All errors are logged to the workspace `errors` state and persisted in the task's `metadata.error_history`.

## Idempotency

Every task dispatch carries a unique `execution_id` (a UUID). Agents must include this `execution_id` in their output. The execution engine uses it to deduplicate responses:

1. If an output with the same `execution_id` has already been processed, the duplicate is silently discarded.
2. If an agent receives a dispatch for a task it has already completed, it returns the cached result (keyed by `execution_id`).
3. Re-dispatches (from retries) generate a new `execution_id`.

This ensures that network retries, agent restarts, and scheduler ticks do not cause duplicate work.

## Execution Graph

The execution graph is a directed acyclic graph (DAG) derived from the task dependency graph. It is computed by the SpecWeave compiler during planning document generation and stored as a serialized DAG in `docs/architecture/execution_graph.md`. The execution engine reads this DAG to:

- Determine the topological order of task execution
- Identify parallelization opportunities
- Detect deadlocks (tasks that are blocked by unsatisfiable dependencies)
- Compute the critical path for milestone scheduling

See [docs/architecture/execution_graph.md](../architecture/execution_graph.md) for the detailed DAG specification.

## Cross-References

- Task fields, lifecycle, and status transitions are in [task_model.md](task_model.md)
- Workspace configuration selects the execution strategy; see [workspace_model.md](workspace_model.md)
- Tasks are defined as nodes in [graph_nodes.md](graph_nodes.md)
- Task dependencies use `depends_on` edges; see [graph_edges.md](graph_edges.md)
- Agent assignment uses `assigned_to` edges; see [graph_edges.md](graph_edges.md)
- Approval workflow gates are in [approval_model.md](approval_model.md)
- LLM provider plugins affect dispatch; see [plugin_model.md](plugin_model.md)
- Architecture-level execution graph is in [docs/architecture/execution_graph.md](../architecture/execution_graph.md)
