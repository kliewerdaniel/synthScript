# Phase 2: Core Infrastructure

**Status:** Not started
**Dependencies:** [Phase 1: Documentation Foundation](../planning/phase_1.md)
**Produces:** CLI scaffold, knowledge graph engine, Markdown parser, SynthScript compiler stub, SpecWeave planner stub
**Estimated effort:** 10-14 days

## Overview

Phase 2 builds the foundational infrastructure. The CLI is scaffolded, the knowledge graph engine can construct an in-memory graph from ingested Markdown, and stubs for the SynthScript compiler and SpecWeave planner are wired together. At the end of Phase 2, the CLI can read a repository of Markdown files, parse them, and produce an in-memory graph.

## Deliverables

| Component | Description | Links |
|---|---|---|
| CLI Scaffold | Entry point with subcommands for `ingest`, `graph`, `compile`, `plan`, `run` | [Execution Model](../specifications/execution_model.md) |
| Knowledge Graph Engine | In-memory graph with node types, edge types, traversal, and serialization | [Knowledge Graph Spec](../specifications/knowledge_graph.md), [Graph Nodes](../specifications/graph_nodes.md), [Graph Edges](../specifications/graph_edges.md) |
| Markdown Parser | Parses Markdown files into graph nodes (documents, headings, links, code blocks) | [Data Model](../architecture/data_model.md) |
| SynthScript Compiler Stub | Reads the graph and produces intermediate SynthScript representation; initially a pass-through | [SpecWeave Integration](../architecture/components.md) |
| SpecWeave Planner Stub | Reads SynthScript and produces planning documents; initially returns a skeleton plan | [Execution Graph](../architecture/execution_graph.md) |
| In-Memory Graph Serialization | Graph can be exported to JSON/GraphML for debugging | [Future Features](../planning/future_features.md#graph-visualization) |

## Acceptance Criteria

1. `specweave-cli ingest ./docs` parses all `.md` files in the given directory.
2. The knowledge graph contains nodes for each document, heading, and recognized entity.
3. Edges are created for cross-references, document structure (contains), and explicit links.
4. `specweave-cli graph export --format json` produces a valid JSON representation of the graph.
5. `specweave-cli compile` reads the graph and produces a SynthScript output (initially a 1:1 mapping of graph nodes to script lines).
6. `specweave-cli plan` reads SynthScript and produces a skeleton plan document.
7. All subcommands print usage information when invoked with `--help`.
8. The entire pipeline runs without errors on the project's own `docs/` directory.

## Open Questions

- Should the graph engine support forward-only traversal or full bidirectional navigation from the start?
- What is the serialization format for SynthScript -- YAML, TOML, custom DSL, or JSON?
- Should the Markdown parser extract only structural elements (headings, links) or also semantic content (definitions, code blocks)?
- How should the CLI handle errors mid-pipeline -- fail fast, or accumulate warnings and continue?
- Should the in-memory graph support streaming for large documentation sets, or is batch load sufficient for MVP?
- What testing framework should the CLI scaffold use?

## Assumptions

- The documentation tree is finite and fits in memory (under 100 MB).
- Markdown files follow standard GFM; no custom extensions are required.
- The knowledge graph can be rebuilt from scratch; incremental updates are deferred.
- Nodes have a fixed schema defined in `docs/specifications/graph_nodes.md`; schema evolution is out of scope.
- The CLI will be written in TypeScript/Node.js (consistent with AgentRQ ecosystem).
- The "planning" pipeline step does not yet require an LLM -- stub output is acceptable.

## Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Markdown variance across repos breaks parser | Medium | High | Support GFM subset first; add extension points for custom dialects |
| In-memory graph does not scale to real-world repos | Low | Medium | Profile with target repo; add pagination if needed; defer persistent storage |
| CLI design becomes unwieldy with subcommands | Medium | Low | Use a well-known CLI framework (commander, yargs, oclif) from the start |
| Stub outputs are misleading -- appear functional but are not | Medium | High | Prefix all stub output with `[STUB]` or similar marker |
| Language choice (TypeScript) conflicts with team preferences | Low | Medium | Confirm before Phase 2 starts; document rationale in `docs/architecture/components.md` |

## Dependencies on Other Documents

- [Graph Nodes](../specifications/graph_nodes.md) -- node type definitions the engine must implement
- [Graph Edges](../specifications/graph_edges.md) -- edge type definitions
- [Execution Model](../specifications/execution_model.md) -- defines pipeline stages the CLI orchestrates
- [Data Model](../architecture/data_model.md) -- runtime data structures

## Definition of Done

- CLI builds and installs from source.
- `specweave-cli ingest ./docs` produces an in-memory graph.
- `specweave-cli graph export --format json` produces valid JSON.
- All pipeline stubs pass control to the next stage without errors.
- Integration test on the project's own `docs/` passes.
- Phase 2 is marked complete; Phase 3 begins.
