# Graph Node Types

This document defines every node type in the SpecWeave AgentRQ knowledge graph. All nodes share the following common base fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUIDv7 | Globally unique identifier |
| `type` | string | Node type (one of the types below) |
| `label` | string | Human-readable name |
| `revision` | integer | Monotonically increasing revision number |
| `previous_revision` | UUID | ID of the previous revision, or null |
| `created_at` | ISO-8601 | Creation timestamp |
| `updated_at` | ISO-8601 | Last modification timestamp |
| `deleted_at` | ISO-8601 | Soft-delete timestamp, or null |
| `metadata` | object | Arbitrary key-value pairs for extensibility |
| `tags` | string[] | Free-form tag list |

---

## Book

A published book or long-form reference.

**Fields:** `title`, `authors`, `isbn`, `publisher`, `publication_year`, `url`, `summary`

**Constraints:** At least one of `isbn` or `url` must be provided.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Book",
  "label": "Designing Data-Intensive Applications",
  "title": "Designing Data-Intensive Applications",
  "authors": ["Martin Kleppmann"],
  "isbn": "978-1449373320",
  "publication_year": 2017,
  "summary": "..."
}
```

**Relationships:** `references` (to Concept, Specification), `generated_from` (from Document)

---

## Blog

A blog post or article.

**Fields:** `title`, `authors`, `url`, `published_date`, `site_name`, `summary`

**Constraints:** `url` is required.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Blog",
  "label": "Knowledge Graphs for Spec-Driven Development",
  "title": "Knowledge Graphs for Spec-Driven Development",
  "authors": ["user"],
  "url": "https://example.com/kg-sdd",
  "published_date": "2025-06-01",
  "summary": "..."
}
```

**Relationships:** `references` (to Concept, Specification, Research)

---

## Repository

A Git repository.

**Fields:** `name`, `url`, `description`, `language`, `default_branch`, `topics`, `last_commit_sha`

**Constraints:** `url` must be a valid Git remote URL.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Repository",
  "label": "specweaveagentrq",
  "name": "specweaveagentrq",
  "url": "https://github.com/user/specweaveagentrq",
  "description": "Knowledge-graph-driven spec execution",
  "language": "Python",
  "default_branch": "main"
}
```

**Relationships:** `contains` (to Application, Specification, Document, Task), `implements` (to Specification)

---

## Application

A software application or service.

**Fields:** `name`, `description`, `version`, `repository_id` (ref to Repository), `entry_point`, `language`, `framework`

**Constraints:** `version` must follow semver.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Application",
  "label": "SpecWeave AgentRQ CLI",
  "name": "SpecWeave AgentRQ CLI",
  "description": "CLI tool for spec-driven development",
  "version": "0.1.0",
  "repository_id": "01901234-...",
  "language": "Python",
  "framework": "Click"
}
```

**Relationships:** `contains` (to Feature, Bug, Document), `implements` (to Specification), `depends_on` (to Repository)

---

## Specification

A formal specification document (e.g., this file).

**Fields:** `title`, `version`, `status` (draft, review, approved, published), `author`, `approver`, `content_hash`, `file_path`

**Constraints:** `status` must be one of the enumerated values.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Specification",
  "label": "Knowledge Graph Specification",
  "title": "Knowledge Graph Specification",
  "version": "1.0.0",
  "status": "approved",
  "author": "software_architect",
  "approver": "reviewer",
  "file_path": "docs/specifications/knowledge_graph.md"
}
```

**Relationships:** `references` (to Requirement, Concept), `generated_from` (from Research), `implements` (to Application), `contains` (to Requirement)

---

## Requirement

A single functional or non-functional requirement.

**Fields:** `title`, `description`, `priority` (must, should, could, wont), `category` (functional, nonfunctional, performance, security), `status` (proposed, accepted, implemented, deprecated), `specification_id` (ref to Specification)

**Constraints:** `priority` and `category` and `status` must use the enumerated values.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Requirement",
  "label": "CLI must accept --help flag",
  "title": "CLI must accept --help flag",
  "description": "Running the CLI with --help should print usage information.",
  "priority": "must",
  "category": "functional",
  "status": "accepted",
  "specification_id": "01901234-..."
}
```

**Relationships:** `depends_on` (to Requirement), `implements` (to Application), `contains` (to Task)

---

## Task

An executable unit of work.

**Fields:** `title`, `description`, `type` (feature, bugfix, research, documentation, review, chore), `status` (pending, assigned, in_progress, review, approved, rejected, merged, published), `assignee` (ref to Agent or Persona), `dependencies` (refs to Task[]), `acceptance_criteria` (string[]), `artifacts` (refs to Document[]), `requirement_id` (ref to Requirement), `milestone`, `priority`

**Constraints:** Status transitions follow the lifecycle defined in [task_model.md](task_model.md).

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Task",
  "label": "Implement --help flag",
  "title": "Implement --help flag",
  "description": "Add Click-based help output to the CLI entrypoint.",
  "type": "feature",
  "status": "pending",
  "dependencies": [],
  "acceptance_criteria": [
    "Running `specweave --help` prints usage info",
    "Exit code is 0"
  ],
  "requirement_id": "01901234-..."
}
```

**Relationships:** `depends_on` (to Task), `assigned_to` (to Agent, Persona), `generated_from` (from Requirement), `updates` (to Knowledge Graph), `implements` (to Application)

---

## Feature

A product feature, larger in scope than a single task.

**Fields:** `name`, `description`, `status` (proposed, planned, in_progress, completed, deferred), `milestone`, `epic_link`, `tasks` (refs to Task[]), `application_id` (ref to Application)

**Constraints:** A Feature must belong to exactly one Application.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Feature",
  "label": "CLI Help System",
  "name": "CLI Help System",
  "description": "Comprehensive help output for all CLI commands.",
  "status": "planned",
  "application_id": "01901234-..."
}
```

**Relationships:** `contains` (to Task), `implements` (to Requirement), `depends_on` (to Feature)

---

## Bug

A reported defect.

**Fields:** `title`, `description`, `severity` (critical, major, minor, trivial), `status` (reported, triaged, in_progress, fixed, verified, closed), `reported_by`, `fixed_in` (ref to Task), `application_id` (ref to Application), `steps_to_reproduce`, `expected_behavior`, `actual_behavior`

**Constraints:** `severity` and `status` must use the enumerated values.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Bug",
  "label": "--help flag not recognized",
  "title": "--help flag not recognized",
  "severity": "major",
  "status": "reported",
  "reported_by": "user",
  "steps_to_reproduce": ["Run `specweave --help`", "Observe error"],
  "expected_behavior": "Help text is displayed",
  "actual_behavior": "Unknown flag error"
}
```

**Relationships:** `depends_on` (to Task), `references` (to Application), `blocks` (to Feature)

---

## Research

A research note or investigation result.

**Fields:** `title`, `query`, `findings`, `sources` (refs to Book[], Blog[], Document[]), `conclusions`, `confidence` (0.0 - 1.0)

**Constraints:** `confidence` must be between 0.0 and 1.0.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Research",
  "label": "Graph Database Options",
  "title": "Graph Database Options",
  "query": "What graph databases are suitable for local-first spec engines?",
  "findings": "Neo4j, Dgraph, and SQLite with recursive CTEs are candidates.",
  "sources": [],
  "conclusions": "Neo4j is the best fit for Phase 2.",
  "confidence": 0.85
}
```

**Relationships:** `references` (to Concept, Specification), `generated_from` (from Task), `updates` (to Knowledge Graph)

---

## Concept

An abstract idea or term used across the project.

**Fields:** `name`, `definition`, `aliases` (string[]), `related_concepts` (refs to Concept[]), `provenance` (ref to Book, Blog, Research)

**Constraints:** `definition` is required.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Concept",
  "label": "Spec-Driven Development",
  "name": "Spec-Driven Development",
  "definition": "A development methodology where specifications are written before implementation and serve as the source of truth.",
  "aliases": ["SDD", "spec-first"],
  "related_concepts": [],
  "provenance": null
}
```

**Relationships:** `references` (to Concept), `extends` (to Concept)

---

## Persona

A role definition that governs agent behavior. See [persona_model.md](persona_model.md).

**Fields:** `name`, `description`, `responsibilities` (string[]), `tools` (string[]), `graph_visibility` (object), `output_formats` (string[]), `review_criteria` (string[]), `file_path`

**Constraints:** All fields except `file_path` are required.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Persona",
  "label": "Software Architect",
  "name": "Software Architect",
  "description": "Designs system architecture and approves specifications.",
  "responsibilities": ["Design architecture", "Review specs", "Set technical direction"],
  "tools": ["specweave", "ollama"],
  "graph_visibility": { "read": ["*"], "write": ["Specification", "Requirement", "Concept"] },
  "output_formats": ["markdown", "json"],
  "review_criteria": ["Architectural consistency", "Feasibility", "Completeness"],
  "file_path": "docs/personas/software_architect.md"
}
```

**Relationships:** `assigned_to` (from Task), `reviewed_by` (from Task, Specification), `contains` (to Workspace)

---

## Workspace

An execution context for a set of tasks and agents. See [workspace_model.md](workspace_model.md).

**Fields:** `name`, `description`, `graph_id`, `config` (object), `status`

**Constraints:** `graph_id` must reference a valid Knowledge Graph root.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Workspace",
  "label": "Milestone 1 Workspace",
  "name": "Milestone 1 Workspace",
  "description": "Documentation generation for Milestone 1",
  "graph_id": "01901234-...",
  "config": { "execution_strategy": "dependency-graph" },
  "status": "active"
}
```

**Relationships:** `contains` (to Task, Agent), `assigned_to` (to Persona)

---

## Agent

A registered agent capable of executing tasks. An Agent is an instantiation of a Persona.

**Fields:** `name`, `persona_id` (ref to Persona), `provider` (ref to LLM provider plugin), `model`, `status` (idle, busy, offline, error), `last_heartbeat`, `capabilities` (string[])

**Constraints:** `persona_id` must reference a valid Persona node.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Agent",
  "label": "Architect Agent Alpha",
  "name": "Architect Agent Alpha",
  "persona_id": "01901234-...",
  "provider": "ollama",
  "model": "llama3",
  "status": "idle",
  "capabilities": ["spec-generation", "architecture-review"]
}
```

**Relationships:** `assigned_to` (from Task), `reviewed_by` (from Task)

---

## Document

Any generated or ingested document artifact.

**Fields:** `title`, `file_path`, `content_hash`, `mime_type`, `size_bytes`, `generated_by` (ref to Agent or Persona), `status` (draft, review, approved, published, archived)

**Constraints:** `file_path` must be relative to the repository root.

**Example:**

```json
{
  "id": "01901234-...",
  "type": "Document",
  "label": "Knowledge Graph Specification",
  "title": "Knowledge Graph Specification",
  "file_path": "docs/specifications/knowledge_graph.md",
  "content_hash": "sha256:abc123...",
  "mime_type": "text/markdown",
  "size_bytes": 4200,
  "generated_by": "01901234-...",
  "status": "published"
}
```

**Relationships:** `generated_from` (to Task, Specification, Research), `updates` (to Knowledge Graph), `references` (to Concept)

---

## Cross-References

- Relationship types are defined in [graph_edges.md](graph_edges.md)
- Knowledge Graph storage and query interface is in [knowledge_graph.md](knowledge_graph.md)
- Task lifecycle is specified in [task_model.md](task_model.md)
- Persona model is specified in [persona_model.md](persona_model.md)
- Workspace model is specified in [workspace_model.md](workspace_model.md)
