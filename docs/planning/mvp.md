# MVP Specification

**Status:** Not started
**Target:** End of [Phase 4](../planning/phase_4.md)
**Dependencies:** [Phase 1](../planning/phase_1.md), [Phase 2](../planning/phase_2.md), [Phase 3](../planning/phase_3.md), [Phase 4](../planning/phase_4.md)

## Overview

The MVP is the first executable version of SpecWeave AgentRQ. It fulfills the full pipeline from repository ingestion through knowledge graph construction, planning, agent execution, approval, git commit, and documentation regeneration. The MVP is CLI-only, local-first, and requires no external services beyond AgentRQ and optionally Ollama for LLM inference.

## Features IN MVP

| Feature | Description | Phase | Specification |
|---|---|---|---|
| **Markdown Repository Ingestion** | Read a directory of `.md` files and parse them into an in-memory structured representation | Phase 2 | [Graph Nodes](../specifications/graph_nodes.md), [Graph Edges](../specifications/graph_edges.md) |
| **Knowledge Graph Generation** | Construct a graph with typed nodes and edges from ingested content | Phase 2 | [Knowledge Graph Spec](../specifications/knowledge_graph.md) |
| **SynthScript Compilation** | Transform knowledge graph into SynthScript intermediate representation | Phase 2 | [SpecWeave Integration](../architecture/components.md) |
| **SpecWeave Planning Generation** | Produce structured planning documents from SynthScript | Phase 2 | [Execution Model](../specifications/execution_model.md) |
| **Execution Graph Construction** | Decompose plans into a directed graph of executable tasks | Phase 3 | [Execution Graph](../architecture/execution_graph.md) |
| **AgentRQ Task Creation** | Submit tasks from the execution graph to AgentRQ-managed agents | Phase 3 | [Task Model](../specifications/task_model.md) |
| **Agent Pipeline Execution** | Orchestrate agent execution, collect results, handle failures | Phase 3 | [Agent Pipeline](../architecture/agent_pipeline.md) |
| **Human Approval Workflow** | CLI-based approval gate showing diffs before commit | Phase 3 | [Approval Model](../specifications/approval_model.md) |
| **Git Commit Automation** | Stage and commit approved changes with structured messages | Phase 3 | [Workspace Model](../specifications/workspace_model.md) |
| **Documentation Generation** | Rebuild documentation from the updated knowledge graph | Phase 4 | [Knowledge Graph Update](../architecture/knowledge_graph.md) |
| **Artifact-Feedback Loop** | Update knowledge graph with generated artifacts | Phase 4 | [Plugin Model](../specifications/plugin_model.md) |
| **Self-Improvement** | Pipeline can run on its own repository to produce updated docs | Phase 4 | N/A |
| **Plugin System (Basic)** | Load external components via configuration for LLM providers and doc generators | Phase 4 | [Plugin Model](../specifications/plugin_model.md) |

## Features NOT IN MVP

| Feature | Rationale | Future Reference |
|---|---|---|
| Web UI | CLI-first approach; UI adds frontend complexity with no architectural value at MVP stage | [Future Features](../planning/future_features.md#web-ui) |
| Real-time collaboration | Requires synchronization, WebSocket, or shared graph state -- out of scope for local-first MVP | [Future Features](../planning/future_features.md#real-time-collaboration) |
| Multi-repository support | Single-repo scope reduces complexity; multi-repo adds graph merging and cross-repo links | [Future Features](../planning/future_features.md#multi-repo-support) |
| Advanced graph visualizations | Console-based graph export (JSON) is sufficient; interactive viz is a UI concern | [Future Features](../planning/future_features.md#advanced-graph-visualization) |
| Automatic PR creation | Git commit is sufficient; PR creation depends on specific forge APIs (GitHub, GitLab) | [Future Features](../planning/future_features.md#auto-pr-creation) |
| CI/CD integration | Pipeline is designed to run locally; CI integration requires runner adaptation | [Future Features](../planning/future_features.md#cicd-integration) |
| Plugin marketplace | Basic plugin loading works; marketplace adds publishing, versioning, discovery | [Future Features](../planning/future_features.md#plugin-marketplace) |
| Multi-language support | MVP focuses on English documentation; i18n is an orthogonal concern | [Future Features](../planning/future_features.md#multi-language-support) |
| Vector search across graph | Text search on graph node content is sufficient; vector search requires embeddings infrastructure | [Future Features](../planning/future_features.md#vector-search) |
| Persistent graph storage | In-memory graph is sufficient for MVP; persistent storage adds database dependency | [Technical Debt](../planning/technical_debt.md) |
| Advanced error recovery | Minimal error handling at MVP; retry and recovery are post-MVP | [Technical Debt](../planning/technical_debt.md) |
| Parallel task execution | Synchronous execution is simpler and sufficient for MVP | [Technical Debt](../planning/technical_debt.md) |

## Acceptance Criteria

1. `specweave-cli run` ingests `docs/`, builds a graph, compiles SynthScript, produces a plan, generates tasks, executes them via AgentRQ, presents the result for approval, and commits on approval.
2. The pipeline works end-to-end on the SpecWeave AgentRQ project itself.
3. Every approved pipeline run produces at least one git commit.
4. The approval gate can reject changes, preventing a commit.
5. Running the pipeline twice produces a stable state (no unexpected changes on the second run).
6. Plugin configuration is read from a file and a sample plugin can be loaded.
7. Documentation regeneration produces valid Markdown.

## Exclusions (Explicit Non-Goals)

- The MVP does not include a graphical user interface.
- The MVP does not support real-time multi-user collaboration.
- The MVP does not persist the knowledge graph between runs (rebuilds from scratch).
- The MVP does not support deployment to cloud infrastructure.
- The MVP does not include automated test generation or test execution.
- The MVP does not require an internet connection except for AgentRQ and optional LLM APIs.

## Risks Specific to MVP

| Risk | Impact | Mitigation |
|---|---|---|
| Pipeline is too slow for practical use | Medium | Profile after Phase 3; optimize hot paths or add progress reporting |
| Agents produce unusable output | High | Add automated quality gates (compile check, lint) before approval |
| Lack of UI limits adoption | Medium | Document CLI workflow thoroughly; accept CLI-first constraint for MVP |
| AgentRQ integration breaks | High | Abstract AgentRQ behind interface; write integration tests |
