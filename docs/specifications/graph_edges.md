# Graph Edge Types

Edges define directed relationships between two nodes in the knowledge graph. All edges share these base fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUIDv7 | Globally unique identifier |
| `type` | string | Relationship type (one defined below) |
| `source_id` | UUIDv7 | Source node ID |
| `target_id` | UUIDv7 | Target node ID |
| `weight` | float (0.0-1.0) | Optional strength or confidence of the relationship |
| `properties` | object | Relationship-specific metadata |
| `revision` | integer | Monotonically increasing revision number |
| `created_at` | ISO-8601 | Creation timestamp |
| `deleted_at` | ISO-8601 | Soft-delete timestamp, or null |

Where `type` is not explicitly stated, cardinality is `N:N` (many-to-many).

---

## depends_on

Indicates that the source node depends on the target node. The target must be completed or satisfied before the source can proceed.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Task, Feature, Requirement, Bug | The dependent entity |
| Target node types | Task, Feature, Requirement, Bug | The prerequisite entity |
| Cardinality | N:N | A node may depend on many and be depended on by many |
| Cycles | Forbidden | A cyclical dependency is invalid and must be rejected on insertion |

**Example:** Task "Implement --help flag" depends_on Task "Define CLI command structure"

```json
{
  "id": "01901234-...",
  "type": "depends_on",
  "source_id": "<task-implement-help>",
  "target_id": "<task-define-cli-structure>",
  "weight": 1.0,
  "properties": { "kind": "hard" }
}
```

---

## implements

Indicates that the source node implements or realizes the target node.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Application, Feature, Task, Document | The implementation artifact |
| Target node types | Specification, Requirement | The thing being implemented |
| Cardinality | N:1 | A task may implement one requirement; a requirement may be implemented by many tasks |

**Example:** Feature "CLI Help System" implements Requirement "CLI must accept --help flag"

```json
{
  "id": "01901234-...",
  "type": "implements",
  "source_id": "<feature-cli-help>",
  "target_id": "<req-help-flag>",
  "weight": 1.0,
  "properties": { "coverage": "full" }
}
```

---

## references

Indicates that the source node references the target node as a source, citation, or related material.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Any | The node making the reference |
| Target node types | Any | The referenced node |
| Cardinality | N:N | Unrestricted |

**Example:** Research "Graph Database Options" references Book "Designing Data-Intensive Applications"

```json
{
  "id": "01901234-...",
  "type": "references",
  "source_id": "<research-graph-dbs>",
  "target_id": "<book-ddia>",
  "weight": 0.7,
  "properties": { "page": "Chapter 2", "context": "Distributed data stores" }
}
```

---

## generated_from

Indicates that the source node was produced as output from the target node. This is a provenance edge.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Document, Task, Requirement, Specification | The generated artifact |
| Target node types | Task, Research, Specification, Requirement | The source that produced it |
| Cardinality | N:1 | An artifact has one source; a source may produce many artifacts |

**Example:** Document "Knowledge Graph Specification" generated_from Task "Write KG specification"

```json
{
  "id": "01901234-...",
  "type": "generated_from",
  "source_id": "<doc-kg-spec>",
  "target_id": "<task-write-kg-spec>",
  "weight": 1.0,
  "properties": {}
}
```

---

## assigned_to

Assigns a task to an agent or persona for execution.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Task | The assigned work |
| Target node types | Agent, Persona | The assignee |
| Cardinality | N:1 | A task has exactly one assignee at a time; an agent may have many assigned tasks |
| Lifecycle | Reassignable | Changing assignee creates a new edge; previous edges are soft-deleted |

**Example:** Task "Implement --help flag" assigned_to Agent "Architect Agent Alpha"

```json
{
  "id": "01901234-...",
  "type": "assigned_to",
  "source_id": "<task-implement-help>",
  "target_id": "<agent-alpha>",
  "weight": 1.0,
  "properties": { "assigned_by": "project_manager", "assigned_at": "2025-06-01T00:00:00Z" }
}
```

---

## reviewed_by

Indicates that the source node was reviewed by the target node (agent or persona).

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Task, Specification, Document, Bug | The reviewed entity |
| Target node types | Agent, Persona | The reviewer |
| Cardinality | N:N | A task may be reviewed by multiple reviewers; an agent may review many items |
| Properties | `outcome`, `comments`, `reviewed_at` | Review result |

**Example:** Task "Implement --help flag" reviewed_by Persona "Reviewer" with approval

```json
{
  "id": "01901234-...",
  "type": "reviewed_by",
  "source_id": "<task-implement-help>",
  "target_id": "<persona-reviewer>",
  "weight": 1.0,
  "properties": {
    "outcome": "approved",
    "comments": "LGTM -- concise and correct.",
    "reviewed_at": "2025-06-02T00:00:00Z"
  }
}
```

---

## blocks

Indicates that the source node is blocked by the target node. Stronger than `depends_on`; a blocking relationship prevents any work on the source.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Task, Feature, Bug | The blocked entity |
| Target node types | Task, Feature, Bug, Requirement | The blocking entity |
| Cardinality | N:N | A task may be blocked by many issues; an issue may block many tasks |

**Example:** Bug "CLI crashes on empty input" blocks Feature "CLI Help System"

```json
{
  "id": "01901234-...",
  "type": "blocks",
  "source_id": "<bug-cli-crash>",
  "target_id": "<feature-cli-help>",
  "weight": 1.0,
  "properties": { "reason": "Cannot ship help system while CLI is unstable" }
}
```

---

## contains

Indicates that the source node contains or is composed of the target node. A hierarchy edge.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Repository, Application, Feature, Workspace, Specification, Persona | The container |
| Target node types | Application, Specification, Document, Task, Agent, Feature, Requirement | The contained item |
| Cardinality | 1:N | A container may hold many items; an item belongs to exactly one container |
| Hierarchy depth | Unlimited | A Specification may contain Requirements, which may contain Tasks |

**Example:** Workspace "Milestone 1 Workspace" contains Task "Write KG specification", Task "Write node types spec", and more

```json
{
  "id": "01901234-...",
  "type": "contains",
  "source_id": "<workspace-m1>",
  "target_id": "<task-write-kg-spec>",
  "weight": 1.0,
  "properties": {}
}
```

---

## extends

Indicates that the source node extends or specializes the target node. Used primarily for Concept and Specification inheritance.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Concept, Specification | The specialized entity |
| Target node types | Concept, Specification | The base entity |
| Cardinality | N:1 | A concept may extend one parent; a parent may be extended by many children |
| Cycles | Forbidden | Circular extension is invalid |

**Example:** Concept "Spec-Driven Development" extends Concept "Development Methodology"

```json
{
  "id": "01901234-...",
  "type": "extends",
  "source_id": "<concept-sdd>",
  "target_id": "<concept-dev-methodology>",
  "weight": 1.0,
  "properties": {}
}
```

---

## updates

Indicates that the source node updates or feeds information back into the target node. Used for the artifact feedback loop.

| Field | Cardinality | Semantics |
|---|---|---|
| Source node types | Document, Task, Research | The artifact that produces new knowledge |
| Target node types | Knowledge Graph (meta-node), Concept, Specification | The knowledge being updated |
| Cardinality | N:N | An artifact may update multiple nodes; a node may be updated by many artifacts |

**Example:** Document "Execution Report" updates Knowledge Graph

```json
{
  "id": "01901234-...",
  "type": "updates",
  "source_id": "<doc-exec-report>",
  "target_id": "<kg-root>",
  "weight": 1.0,
  "properties": { "summary": "Added 3 new nodes, updated 2 existing nodes" }
}
```

---

## Validation Rules

1. **No dangling edges.** An edge's `source_id` and `target_id` must reference existing, non-deleted nodes.
2. **Type constraints.** Only the source/target type combinations listed above are valid. Any other combination must be rejected.
3. **Cycle detection.** The `depends_on`, `extends`, and `blocks` edge types require cycle detection on insertion.
4. **Uniqueness.** The tuple `(source_id, type, target_id)` must be unique among non-deleted edges. Re-creating the same edge is a no-op.
5. **Soft delete.** Removing an edge sets `deleted_at`; it is not erased from the graph.

## Cross-References

- Node types are defined in [graph_nodes.md](graph_nodes.md)
- Knowledge Graph query and storage semantics are in [knowledge_graph.md](knowledge_graph.md)
- Task dependencies use `depends_on` edges; see [task_model.md](task_model.md)
- Approval workflows use `reviewed_by` edges; see [approval_model.md](approval_model.md)
- The artifact feedback loop uses `updates` edges; see [execution_model.md](execution_model.md)
