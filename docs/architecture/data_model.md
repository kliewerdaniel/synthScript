# Data Model

Core data structures used across all layers of the system.

## GraphNode

Represents a single node in the knowledge graph.

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Unique identifier. |
| `type` | NodeType | One of: Book, Blog, Repository, Application, Specification, Requirement, Task, Feature, Bug, Research, Concept, Persona, Workspace, Agent, Document. |
| `label` | string | Human-readable name. |
| `content` | string | Markdown content or description. |
| `properties` | map | Key-value metadata (varies by node type). |
| `embedding` | float[] | Vector embedding of content (optional). |
| `created_at` | datetime | Creation timestamp. |
| `updated_at` | datetime | Last update timestamp. |

See [knowledge_graph.md](knowledge_graph.md) for node type definitions.

## GraphEdge

Represents a typed relationship between two graph nodes.

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Unique identifier. |
| `source_id` | UUID | Source node ID. |
| `target_id` | UUID | Target node ID. |
| `type` | EdgeType | One of: depends_on, implements, references, generated_from, assigned_to, reviewed_by, blocks, contains, extends, updates. |
| `properties` | map | Key-value metadata (e.g., weight, context). |
| `created_at` | datetime | Creation timestamp. |

## SynthScript

Intermediate structured specification produced by the SynthScript Parser.

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Unique identifier. |
| `source_graph_id` | UUID | Reference to the knowledge graph state that produced this script. |
| `nodes` | NodeRef[] | References to graph nodes included in the specification. |
| `edges` | EdgeRef[] | References to graph edges included in the specification. |
| `specifications` | SpecBlock[] | Structured specification blocks (requirements, features, tasks). |
| `metadata` | map | Version, timestamp, parser version. |

Each SpecBlock contains:

| Field | Type | Description |
|---|---|---|
| `type` | string | requirement, feature, task, milestone, acceptance_criteria. |
| `title` | string | Block title. |
| `body` | string | Structured content (YAML or JSON). |
| `references` | UUID[] | Node IDs referenced by this block. |

## SpecWeavePlan

Output of the SpecWeave Compiler. A collection of planning documents.

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Unique identifier. |
| `synthscript_id` | UUID | Source SynthScript. |
| `phases` | Phase[] | Ordered implementation phases. |
| `milestones` | Milestone[] | Milestone definitions with acceptance criteria. |
| `requirements` | Requirement[] | Functional and non-functional requirements. |
| `risks` | Risk[] | Identified risks and mitigations. |
| `metadata` | map | Compiler version, generation timestamp. |

## ExecutionGraph

A directed acyclic graph of tasks with dependencies and assignments.

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Unique identifier. |
| `plan_id` | UUID | Source SpecWeavePlan. |
| `nodes` | Task[] | All tasks in the graph. |
| `edges` | DepEdge[] | Dependency and block edges between tasks. |
| `gates` | Gate[] | Review and approval checkpoints. |
| `status` | string | Current graph status (building, executing, complete, failed). |
| `metadata` | map | Builder version, timestamp. |

## Task

A single unit of executable work.

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Unique identifier. |
| `title` | string | Task title. |
| `description` | string | Detailed description of work. |
| `agent_type` | string | Required agent capability (architect, planner, developer, etc.). |
| `state` | TaskState | Current state: pending, assigned, in_progress, review, approved, rejected, merged, published. |
| `dependencies` | UUID[] | Task IDs that must complete before this task starts. |
| `acceptance_criteria` | string[] | Criteria that must be met for approval. |
| `artifacts` | Artifact[] | Produced artifacts (populated after execution). |
| `assigned_agent` | string | Agent ID (populated on assignment). |
| `reviewer` | string | Agent ID for review (optional). |
| `retry_count` | int | Number of retry attempts. |
| `created_at` | datetime | Creation timestamp. |
| `updated_at` | datetime | Last update timestamp. |

See [state_machine.md](state_machine.md) for state transitions and guards.

## Artifact

A file or document produced by task execution.

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Unique identifier. |
| `task_id` | UUID | Source task. |
| `file_path` | string | Path in the repository. |
| `format` | string | File format (markdown, json, yaml, python, etc.). |
| `content` | string | File content. |
| `hash` | string | Content hash for change detection. |
| `metadata` | map | Agent, timestamp, model used, execution log reference. |
| `created_at` | datetime | Creation timestamp. |

## Relationships

```
GraphNode --[generated_from]--> GraphNode
SynthScript --[references]--> GraphNode
SpecWeavePlan --[references]--> SynthScript
ExecutionGraph --[references]--> SpecWeavePlan
Task --[contains]--> ExecutionGraph
Task --[depends_on]--> Task
Task --[produces]--> Artifact
Artifact --[updates]--> GraphNode
```
