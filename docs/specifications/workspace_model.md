# Workspace Model

A Workspace is the execution context for a set of related tasks, agents, and knowledge graph views. It groups everything needed to carry out a milestone, project phase, or sustained development effort. Every operation in the system runs inside a workspace.

## Workspace Fields

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | UUIDv7 | Yes | Globally unique identifier |
| `name` | string | Yes | Short human-readable name |
| `description` | string | Yes | Purpose of this workspace |
| `graph_id` | UUID | Yes | Root node ID of the graph scope |
| `agent_registry` | map | No | Agent ID to configuration mapping |
| `queue` | array | No | Ordered list of pending task IDs |
| `config` | object | No | Workspace-wide configuration |
| `status` | enum | Yes | `active`, `paused`, `completed`, `archived` |
| `created_at` | ISO-8601 | Yes | Creation timestamp |
| `updated_at` | ISO-8601 | Yes | Last modification timestamp |

### Config Object

The `config` field supports arbitrary keys. Well-known keys include:

| Key | Type | Default | Description |
|---|---|---|---|
| `execution_strategy` | string | `dependency-graph` | One of `sequential`, `parallel`, `dependency-graph`; see [execution_model.md](execution_model.md) |
| `max_concurrent_tasks` | integer | 4 | Maximum parallel tasks (parallel strategies only) |
| `default_max_retries` | integer | 3 | Default retry limit for tasks in this workspace |
| `default_timeout_seconds` | integer | 600 | Default timeout for tasks |
| `require_human_approval` | boolean | true | If true, production changes require human review; see [approval_model.md](approval_model.md) |
| `auto_merge` | boolean | false | If true, merge approved changes automatically |
| `notifications` | object | {} | Notification channels (slack, email, etc.) |
| `llm_provider` | string | `ollama` | Default LLM provider; see [plugin_model.md](plugin_model.md) |
| `graph_backend` | string | `json` | Graph storage backend; see [knowledge_graph.md](knowledge_graph.md) |

## Workspace Components

### Graph Scope

Each workspace has a `graph_id` that points to a root node in the knowledge graph. The workspace's effective graph is the subgraph reachable from that root via `contains` edges. This scopes all queries and mutations: an agent in a workspace cannot see or modify nodes outside its graph scope.

### Agent Registry

The agent registry is a map from agent ID to its effective configuration within the workspace:

```json
{
  "agent-alpha": {
    "persona": "software_architect",
    "model": "llama3",
    "provider": "ollama",
    "capabilities": ["spec-generation", "architecture-review"]
  }
}
```

Agents not registered in the workspace cannot receive tasks in that workspace.

### Queue

The queue is an ordered list of task IDs ready for assignment. Tasks enter the queue when all their dependencies are satisfied (see [task_model.md](task_model.md)). The queue is drained by the execution engine according to the configured `execution_strategy`.

### State

A workspace carries runtime state that is not persisted to the knowledge graph:

| State | Type | Description |
|---|---|---|
| `running_tasks` | UUID[] | Tasks currently being executed |
| `completed_tasks` | UUID[] | Tasks in terminal states |
| `errors` | object[] | Recent execution errors (bounded to 100 entries) |
| `started_at` | ISO-8601 | When the workspace was activated |

## Workspace Lifecycle

1. **Creation.** A workspace is created with a name, description, and graph scope. The agent registry is empty; agents are added via `workspace.add_agent()`.
2. **Population.** Tasks are imported from planning documents or created ad-hoc. Config is tuned.
3. **Activation.** The workspace transitions to `active`. The execution engine begins pulling from the queue.
4. **Execution.** Tasks are dispatched, worked on, reviewed, and merged. The workspace may be `paused` and `resumed` as needed.
5. **Completion.** When all tasks are in terminal states and no more tasks remain in the queue, the workspace transitions to `completed`.
6. **Archival.** Completed workspaces are archived. Archived workspaces are read-only.

## Cross-References

- Workspace nodes in the knowledge graph are defined in [graph_nodes.md](graph_nodes.md)
- Workspaces contain tasks; task lifecycle is in [task_model.md](task_model.md)
- Execution strategies are specified in [execution_model.md](execution_model.md)
- Approval configuration is in [approval_model.md](approval_model.md)
- Agent-to-persona binding is defined in [persona_model.md](persona_model.md)
- Plugin providers are configured in [plugin_model.md](plugin_model.md)
- Graph scope and query interface are in [knowledge_graph.md](knowledge_graph.md)
- Architecture-level execution flow is in [docs/architecture/execution_graph.md](../architecture/execution_graph.md)
