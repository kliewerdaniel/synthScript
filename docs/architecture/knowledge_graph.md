# Knowledge Graph Architecture

The knowledge graph is the canonical source of truth. All project knowledge lives as typed nodes connected by typed relationships. A vector store provides semantic search over node content.

## Node Types

| Node Type | Description |
|---|---|
| Book | A reference book with metadata (title, author, topics). |
| Blog | A blog post or article, typically ingested from markdown. |
| Repository | A git repository with metadata (URL, language, description). |
| Application | A software application described in the graph. |
| Specification | A formal specification document produced by SpecWeave. |
| Requirement | A single requirement extracted from specifications. |
| Task | An executable unit of work assigned to an agent. |
| Feature | A feature described in specifications. |
| Bug | A bug report or defect. |
| Research | A research note or finding. |
| Concept | An abstract concept or domain term with definition. |
| Persona | A user persona with responsibilities, tools, and criteria. |
| Workspace | An AgentRQ workspace. |
| Agent | An agent type registered in AgentRQ. |
| Document | A generic document node (markdown file, generated artifact). |

## Relationship Types

| Relationship | Source | Target | Meaning |
|---|---|---|---|
| `depends_on` | Task | Task | Source task depends on target task completing first. |
| `implements` | Task, Feature | Specification | Source implements the target specification. |
| `references` | Any | Any | Source references the target for context. |
| `generated_from` | Artifact, Document | Node | Source was generated from the target node. |
| `assigned_to` | Task | Agent | Task is assigned to the target agent type. |
| `reviewed_by` | Task | Agent | Task is reviewed by the target agent type. |
| `blocks` | Task | Task | Source task blocks the target from execution. |
| `contains` | Document, Workspace | Node | Source contains the target as a child. |
| `extends` | Specification | Specification | Source extends the target specification. |
| `updates` | Artifact | Node | Source artifact updates information in the target node. |

## Storage Approach

- **Graph database**: Local-first, file-based graph storage (JSON-based adjacency list). Stored in `knowledge/graph/`.
- **Vector store**: Embeddings generated via Ollama, stored in a local vector index. Used for semantic similarity queries and content retrieval.
- **Index**: An inverted index over node labels and content enables fast lookup by type, property, or relationship.

## Query Patterns

| Pattern | Purpose |
|---|---|
| `get_node(id)` | Retrieve a single node by ID. |
| `get_neighbors(id, relationship)` | Find all nodes connected by a specific relationship type. |
| `get_nodes_by_type(type)` | List all nodes of a given type (e.g., all Tasks). |
| `traverse(start, path)` | Follow a path of relationships from a start node. |
| `semantic_search(query)` | Find nodes whose content is semantically similar to the query. |
| `subgraph(ids)` | Extract a subgraph containing specified nodes and their connections. |

## Graph Update Flow

1. Artifacts are produced by agent execution.
2. The Artifact Processor extracts node content and relationship data.
3. New nodes are created (Artifact, Document) with `generated_from` edges to source nodes.
4. Existing nodes are updated with `updates` edges from new artifacts.
5. The knowledge graph index is rebuilt.
6. Vector embeddings are regenerated for changed nodes.

See [event_flow.md](event_flow.md) for the events that trigger graph updates.
