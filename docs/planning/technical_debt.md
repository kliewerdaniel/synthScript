# Anticipated Technical Debt

**Status:** Tracking document (living)
**Last updated:** Phase 1 baseline

This document catalogs known areas where the [MVP](../planning/mvp.md) implementation will take shortcuts, defer optimizations, or accept simpler solutions that will need rework in future iterations.

## Early SynthScript Compiler Simplicity

**Area:** SynthScript compilation
**Phase:** [Phase 2](../planning/phase_2.md)

The SynthScript compiler in Phase 2 is a stub that produces a 1:1 mapping of graph nodes to script lines. It does not perform semantic analysis, optimization, or code generation.

**Debt:** The stub will need a full rewrite once the SynthScript language design stabilizes and real-world compilation demands emerge.

**Mitigation:** Define the SynthScript output format clearly in [docs/specifications/](../specifications/) so the stub produces structurally valid output from the start. Isolate the compiler behind a clear interface so replacement is localized.

**Retirement criteria:** The compiler can produce a complete, executable specification from any well-formed knowledge graph.

## In-Memory Graph vs Persistent Storage

**Area:** Knowledge graph engine
**Phase:** [Phase 2](../planning/phase_2.md)

The knowledge graph exists only in memory during a pipeline run. It is rebuilt from scratch on every invocation. There is no caching, checkpointing, or persistent storage.

**Debt:** Large repositories will incur repeated parsing overhead. State is lost between runs, preventing incremental updates and long-running graph evolution.

**Mitigation:** Design the graph engine with a storage abstraction (interface) from the start. The in-memory implementation is one provider; a future persistent store (SQLite, Neo4j, or similar) is another.

**Retirement criteria:** The graph engine supports at least one persistent backend (e.g., SQLite) without changes to the rest of the pipeline.

**Cross-reference:** [Knowledge Graph Spec](../specifications/knowledge_graph.md)

## Synchronous Agent Execution

**Area:** Agent pipeline
**Phase:** [Phase 3](../planning/phase_3.md)

Agents execute sequentially. The pipeline waits for each agent to complete before proceeding. There is no parallelism, no concurrent task execution, and no distributed execution.

**Debt:** Pipeline throughput is limited by the slowest task. Multi-agent scenarios will not realize the full potential of parallel execution.

**Mitigation:** Ensure AgentRQ tasks are independent (no shared mutable state) so parallel execution can be added without rearchitecting task dependencies.

**Retirement criteria:** The pipeline can execute independent tasks in parallel, with configurable concurrency limits.

**Cross-reference:** [Execution Model](../specifications/execution_model.md), [Agent Pipeline](../architecture/agent_pipeline.md)

## Minimal Error Handling

**Area:** All phases
**Phases:** [Phase 2](../planning/phase_2.md), [Phase 3](../planning/phase_3.md), [Phase 4](../planning/phase_4.md)

Error handling throughout the MVP is minimal. Failures during ingestion, compilation, task execution, or commit produce generic error messages and abort the pipeline. There is no retry, partial recovery, or resume capability.

**Debt:** Users may lose work if the pipeline fails late in execution. Debugging failures requires reading the error and re-running from scratch.

**Mitigation:** Implement a checkpoint mechanism that allows resumption from the last successful stage. Wrap every pipeline stage in a try-catch that produces diagnostic context.

**Retirement criteria:** The pipeline can resume from any stage after a failure. Error messages include the specific stage, input context, and suggested remediation.

## Command-Line Parsing Fragility

**Area:** CLI scaffold
**Phase:** [Phase 2](../planning/phase_2.md)

The CLI uses a standard argument parser with manual validation. Subcommand routing, argument typing, and help text are minimally implemented.

**Debt:** As subcommands and flags grow, manual validation becomes error-prone. Poor error messages on invalid input frustrate users.

**Mitigation:** Choose a mature CLI framework (commander, oclif) that provides structured subcommand definition, type coercion, and automatic help generation. Validate all inputs at the boundary, not in pipeline code.

**Retirement criteria:** All CLI commands have validated typed arguments, comprehensive help output, and user-friendly error messages for invalid input.

## Test Coverage Gaps

**Area:** All phases
**Phases:** [Phase 2](../planning/phase_2.md), [Phase 3](../planning/phase_3.md), [Phase 4](../planning/phase_4.md)

The MVP prioritizes functionality over test coverage. Unit tests exist for core logic, but integration tests, edge cases, and failure-mode tests are sparse.

**Debt:** Regressions may go undetected. Refactoring is risky without a safety net. Low confidence in edge-case behavior.

**Mitigation:** Maintain a minimum coverage threshold for core modules (graph engine, parser, task generator). Add integration tests for the full pipeline before closing Phase 3.

**Retirement criteria:** Core modules have >80% line coverage. The full pipeline has integration tests covering at least the happy path, the rejection path, and three failure modes.

## Plugin System Maturity

**Area:** Plugin system
**Phase:** [Phase 4](../planning/phase_4.md)

The plugin system in Phase 4 supports basic configuration-declared plugins. There is no dynamic loading, no lifecycle hooks, no versioning, and no dependency management.

**Debt:** Extending the system with complex plugins requires modifying pipeline code. The plugin API may prove too narrow for real-world use cases.

**Mitigation:** Define a minimal but extensible plugin interface in Phase 4. Add at least one non-trivial plugin (e.g., a custom documentation generator) to validate the API before declaring it stable.

**Retirement criteria:** Plugins can register lifecycle hooks before and after any pipeline stage. Plugins can be loaded from external packages without code modification.

**Cross-reference:** [Plugin Model](../specifications/plugin_model.md)

## AgentRQ Client Coupling

**Area:** Agent integration
**Phase:** [Phase 3](../planning/phase_3.md)

The AgentRQ client is tightly coupled to the current AgentRQ API. There is no abstraction layer; AgentRQ data structures leak into pipeline code.

**Debt:** Migrating to a different version of AgentRQ or replacing it with an alternative requires changes throughout the pipeline.

**Mitigation:** Define an internal task execution interface. Implement the AgentRQ client as one adapter behind that interface. Keep pipeline code unaware of AgentRQ-specific types.

**Retirement criteria:** The pipeline can be configured to use a different task execution backend by changing one configuration value.

## Markdown Parser Completeness

**Area:** Markdown ingestion
**Phase:** [Phase 2](../planning/phase_2.md)

The Markdown parser handles standard GFM but does not support custom containers, embedded diagrams, frontmatter with complex types, or code block metadata.

**Debt:** Repositories using advanced Markdown features will lose information during ingestion. Users must restrict their documentation to the supported subset.

**Mitigation:** Parse frontmatter at minimum (YAML key-value pairs). Gracefully skip or warn on unsupported constructs.

**Retirement criteria:** The parser supports frontmatter, code blocks with language metadata, tables, and definition lists.

## Open Questions

- Should technical debt items be tracked in an issue tracker (GitHub Issues) or remain as a planning document?
- What is the acceptable timeline for retiring each debt item -- next phase, next release, or when it causes a specific pain point?
- Should we budget explicit time for debt retirement in each phase?

## Acceptance Criteria for This Document

- Each debt item identifies the originating phase and affected components.
- Each debt item has a clear retirement criterion.
- Debt items are prioritized by impact (not all debt is equal).
- The document is reviewed and updated at the end of each phase.
