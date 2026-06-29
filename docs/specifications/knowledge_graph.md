# Knowledge Graph

## Purpose

The Knowledge Graph is the canonical source of truth for SpecWeave AgentRQ. It stores every entity (node) and relationship (edge) that the system knows about: specifications, requirements, tasks, code artifacts, research notes, personas, and more. All downstream processes -- SynthScript compilation, SpecWeave planning, AgentRQ task execution, and artifact feedback -- read from and write to the graph.

## Design Principles

- **Single source of truth.** Every fact about the project exists in exactly one place in the graph.
- **Immutable history.** Nodes and edges are versioned; updates append new revisions rather than overwriting.
- **Query-first.** The graph exposes a query interface that all system components use; no component accesses the storage layer directly.
- **Local-first.** The default backend runs on the developer's machine via Ollama and local files. No cloud dependency is required.
- **Git-syncable.** The serialized graph format is plain text (JSON) that can be committed, diffed, and merged with Git.

## Storage Backend

### Phase 1: JSON Files

The initial implementation stores the graph as a directory of JSON files:

```
knowledge/
  nodes/
    00000001.json
    00000002.json
    ...
  edges/
    00000001.json
    00000002.json
    ...
  indexes/
    by_type.json
    by_label.json
  meta.json
```

Each node and edge file contains the full entity along with its revision history. Indexes provide type-based and label-based lookups without scanning the entire store.

### Phase 2: Graph Database

When the JSON backend becomes a bottleneck (projected at >10,000 nodes), a dedicated graph database (Neo4j) replaces the file store. The JSON format remains available as an export/import format for Git-based workflows. See [plugin_model.md](plugin_model.md) for the graph database plugin interface.

## Query Interface

The graph exposes a single `KnowledgeGraph` interface with the following operations:

| Operation | Description |
|---|---|
| `get_node(id)` | Retrieve a node by ID |
| `get_nodes(ids)` | Batch retrieve nodes |
| `find_nodes(type, filters)` | Query nodes by type and field predicates |
| `get_edges(from_id, rel_type)` | Get outgoing edges for a node |
| `get_incoming_edges(to_id, rel_type)` | Get incoming edges for a node |
| `traverse(start_id, path_pattern)` | Walk the graph along a relationship pattern |
| `add_node(node)` | Insert a new node |
| `update_node(id, fields)` | Update fields (creates a new revision) |
| `add_edge(edge)` | Insert a new edge |
| `remove_edge(id)` | Soft-delete an edge |
| `query(cypher)` | Raw Cypher query (graph DB backend only) |

All queries return immutable snapshots. Mutations return the new revision ID.

## Update Semantics

1. **Append-only.** Mutations never delete or overwrite data. Each update creates a new revision.
2. **Revision chain.** Nodes and edges carry a `revision` integer and a `previous_revision` pointer.
3. **Soft delete.** Removing a node or edge sets a `deleted_at` timestamp. The entity remains in the graph for audit purposes.
4. **Conflict resolution.** When two agents modify the same node concurrently, the last write wins. A conflict log records the overridden revision.

## Sync with Git

The JSON backend serializes the graph on every mutation. On `git commit`, the entire `knowledge/` directory is included. This enables:

- **Diffing changes between revisions** -- `git diff knowledge/`
- **Branch-based experimentation** -- create a branch, run agents, inspect results, merge or discard
- **CI validation** -- run graph integrity checks on every PR that touches `knowledge/`
- **Reproducibility** -- any commit contains the exact graph state needed to reproduce a build

A `kg-sync` command (planned) pushes and pulls graph deltas between the local Git clone and a remote graph database when the Neo4j backend is active.

## Cross-References

- Node types are defined in [graph_nodes.md](graph_nodes.md)
- Edge types are defined in [graph_edges.md](graph_edges.md)
- The persona model defines graph visibility rules in [persona_model.md](persona_model.md)
- The workspace model scopes graph views in [workspace_model.md](workspace_model.md)
- Plugin interface for alternative backends is in [plugin_model.md](plugin_model.md)
- Architecture-level overview of the data flow is in [docs/architecture/knowledge_graph.md](../architecture/knowledge_graph.md)
