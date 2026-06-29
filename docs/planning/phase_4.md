# Phase 4: Feedback & Iteration

**Status:** Not started
**Dependencies:** [Phase 3: Agent Integration](../planning/phase_3.md)
**Produces:** Knowledge graph update from artifacts, documentation regeneration, self-improvement cycle, plugin system
**Estimated effort:** 10-14 days

## Overview

Phase 4 closes the feedback loop. After agents produce artifacts, the knowledge graph is updated to reflect new code, documents, and relationships. Documentation is regenerated from the updated graph. A self-improvement cycle demonstrates the pipeline running on its own repository. A plugin system opens the architecture to extension.

## Deliverables

| Component | Description | Links |
|---|---|---|
| Artifact Ingestion | Parses generated code and documentation files back into the knowledge graph | [Knowledge Graph Update](../architecture/knowledge_graph.md) |
| Graph Merge Engine | Merges new nodes/edges from artifact ingestion into the existing graph, resolving conflicts | [Data Model](../architecture/data_model.md) |
| Documentation Regeneration | Rebuilds `docs/` from the updated graph using SpecWeave planning | [SpecWeave Integration](../architecture/components.md) |
| Self-Improvement Cycle | Pipeline runs on its own repository; generated documentation should eventually match (and improve) the hand-written docs | [MVP](../planning/mvp.md) |
| Plugin System | Extension points for LLM providers, graph databases, vector databases, documentation generators, testing frameworks, deployment targets | [Plugin Model](../specifications/plugin_model.md) |

## Acceptance Criteria

1. After a pipeline run, the knowledge graph contains nodes for generated source files and updated documentation.
2. Edges link generated artifacts to their source specifications (e.g., `generated_from`, `implements`).
3. `specweave-cli graph regenerate` produces updated documentation that correctly describes the current state of the repository.
4. Running `specweave-cli run` on the SpecWeave AgentRQ project itself produces documentation that is functionally equivalent to the hand-written `docs/` tree.
5. At least one plugin (e.g., a custom documentation generator) can be loaded and executed.
6. The pipeline can be configured via a YAML/JSON file to enable or disable specific plugins.
7. Graph updates are idempotent -- running the pipeline twice produces the same final graph state.

## Open Questions

- Should artifact ingestion parse only source code structure (exports, classes, functions) or also inline documentation (JSDoc, comments)?
- How are graph merge conflicts resolved -- last-write-wins, manual resolution, or timestamp-based?
- What is the stability threshold for the self-improvement cycle before declaring Phase 4 complete?
- Should the plugin system support lifecycle hooks (pre-ingest, post-compile, pre-commit) or only replaceable components?
- How is plugin discovery implemented -- filesystem scanning, configuration declaration, or registry?
- Should the self-improvement cycle be gated to prevent infinite loops?

## Assumptions

- The knowledge graph schema is stable enough that artifact ingestion is a pure extension (new nodes added, existing nodes updated, no schema migration required).
- Generated documentation does not need to be identical to hand-written docs -- it must be coherent and accurate.
- The plugin system can start simple (configuration-declared, no dynamic loading) and grow later.
- Graph merge conflicts are rare in practice; simple strategies suffice for MVP.
- The self-improvement cycle converges: successive runs produce smaller and smaller diffs.
- Regenerated documentation replaces (not appends to) existing `docs/` content.

## Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Self-improvement cycle oscillates or diverges | Medium | High | Set a convergence threshold; require manual confirmation before overwriting docs |
| Plugin API is too rigid or too vague | Medium | Medium | Design for the known use cases first; release early, iterate based on real usage |
| Graph merge conflicts become common as graph grows | Low | Medium | Implement conflict detection with clear error messages; allow manual override |
| Artifact ingestion significantly slows pipeline | Medium | Low | Run ingestion as a separate pipeline stage; parallelize if needed |
| Regenerated documentation loses information present in the hand-written version | Medium | High | Preserve hand-written additions as annotations in the graph; flag deletions for review |
| Team resists automated doc generation | Medium | Medium | Keep hand-written docs as source of truth; treat generated docs as a secondary view |

## Dependencies on Other Documents

- [Plugin Model](../specifications/plugin_model.md) -- extension point definitions
- [Knowledge Graph](../architecture/knowledge_graph.md) -- update mechanics
- [Data Model](../architecture/data_model.md) -- merge semantics
- [Future Features](../planning/future_features.md) -- plugin marketplace, vector search

## Definition of Done

- Artifact ingestion produces a correct, merged graph after a pipeline run.
- Documentation regeneration produces coherent output on the test repository.
- Self-improvement cycle runs on its own repo and produces a stable result.
- At least one plugin is implemented and functional.
- Integration test covers the full feedback loop.
- Phase 4 is marked complete; the project is at MVP.
