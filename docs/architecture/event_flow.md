# Event-Driven Architecture

The system is driven by events. Every layer transition, state change, or artifact production publishes an event that consumers react to.

## Event Catalog

### RepoIngested

| Field | Value |
|---|---|
| Producer | CLI command (ingest) |
| Consumers | Knowledge Graph (node creation) |
| Payload | `{ repository_path, files[], metadata{} }` |
| Side Effects | Graph nodes created for each file, relationships established based on directory structure. |

### GraphBuilt

| Field | Value |
|---|---|
| Producer | Knowledge Graph |
| Consumers | SynthScript Parser |
| Payload | `{ node_count, edge_count, root_nodes[] }` |
| Side Effects | SynthScript generation begins. |

### SpecCompiled

| Field | Value |
|---|---|
| Producer | SpecWeave Compiler |
| Consumers | Planning Document Generator |
| Payload | `{ synthscript_id, plans[] }` |
| Side Effects | Planning documents are written to `docs/planning/`, `docs/requirements/`, `docs/specifications/`. |

### PlansGenerated

| Field | Value |
|---|---|
| Producer | Planning Document Generator |
| Consumers | Execution Graph Builder |
| Payload | `{ planning_documents[] }` |
| Side Effects | Execution graph is built from planning documents. Tasks are created with dependencies. |

### TasksCreated

| Field | Value |
|---|---|
| Producer | Execution Graph Builder |
| Consumers | AgentRQ Client |
| Payload | `{ tasks[], execution_graph_id }` |
| Side Effects | Tasks are submitted to AgentRQ queues. |

### TaskAssigned

| Field | Value |
|---|---|
| Producer | AgentRQ Client |
| Consumers | Agent Manager, Knowledge Graph |
| Payload | `{ task_id, agent_type, agent_id }` |
| Side Effects | Knowledge graph updated with `assigned_to` edge. Agent notified. |

### TaskExecuted

| Field | Value |
|---|---|
| Producer | Agent Manager |
| Consumers | Artifact Processor, Execution Graph Builder |
| Payload | `{ task_id, agent_id, artifacts[], execution_log }` |
| Side Effects | Artifacts are validated and stored. Execution graph node is updated. Review gate is triggered. |

### ArtifactProduced

| Field | Value |
|---|---|
| Producer | Artifact Processor |
| Consumers | Documentation Generator, Knowledge Graph |
| Payload | `{ artifact_id, task_id, file_path, format, metadata{} }` |
| Side Effects | Documentation regeneration begins. Knowledge graph update is queued. |

### GraphUpdated

| Field | Value |
|---|---|
| Producer | Knowledge Graph |
| Consumers | All layers (cycle complete) |
| Payload | `{ new_nodes[], updated_nodes[], new_edges[] }` |
| Side Effects | The system may trigger a new cycle (continuous improvement loop) or await user input. |

## Event Flow Diagram

```
CLI --> RepoIngested --> GraphBuilt --> SpecCompiled --> PlansGenerated
                                                              |
                                                              v
                                                       TasksCreated
                                                              |
                                                              v
                                                       TaskAssigned
                                                              |
                                                              v
                                                       TaskExecuted
                                                              |
                                                              v
                                                      ArtifactProduced
                                                              |
                                                              v
                                                       GraphUpdated --> (cycle)
```

## Event Bus

Events are published on an in-process event bus (local-first). Each event carries a standard envelope:

```
{
  "event_type": "...",
  "timestamp": "ISO8601",
  "producer": "...",
  "payload": { ... }
}
```

See [state_machine.md](state_machine.md) for how state transitions produce specific events.
