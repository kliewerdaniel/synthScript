# Requirements

Detailed requirements are documented in [docs/requirements/](requirements/) and [docs/specifications/](specifications/).

## Requirements Documents

- [functional.md](requirements/functional.md) -- Functional requirements
- [nonfunctional.md](requirements/nonfunctional.md) -- Non-functional requirements
- [performance.md](requirements/performance.md) -- Performance requirements
- [security.md](requirements/security.md) -- Security requirements
- [privacy.md](requirements/privacy.md) -- Privacy requirements
- [deployment.md](requirements/deployment.md) -- Deployment requirements
- [testing.md](requirements/testing.md) -- Testing requirements

## Specification Documents

- [knowledge_graph.md](specifications/knowledge_graph.md) -- Knowledge graph schema
- [graph_nodes.md](specifications/graph_nodes.md) -- Node type definitions
- [graph_edges.md](specifications/graph_edges.md) -- Edge type definitions
- [persona_model.md](specifications/persona_model.md) -- Persona model
- [task_model.md](specifications/task_model.md) -- Task model
- [workspace_model.md](specifications/workspace_model.md) -- Workspace model
- [execution_model.md](specifications/execution_model.md) -- Execution model
- [approval_model.md](specifications/approval_model.md) -- Approval model
- [plugin_model.md](specifications/plugin_model.md) -- Plugin model

## Summary of Requirements

### Functional Requirements

1. **Repository Ingestion** -- Read an existing Git repository and parse its documentation and source code into a structured knowledge graph.
2. **Knowledge Graph Management** -- Maintain a graph of typed nodes and relationships with CRUD operations and query support.
3. **SynthScript Generation** -- Generate structured SynthScript specifications from the knowledge graph.
4. **SpecWeave Compilation** -- Compile SynthScript specifications through verification gates: completeness, consistency, dependencies, constraints, coherence, readiness.
5. **Planning Document Generation** -- Produce requirements, tasks, milestones, implementation plans, acceptance criteria, and tests.
6. **Execution Graph Construction** -- Build a directed acyclic graph of tasks with lifecycle states and dependency resolution.
7. **AgentRQ Integration** -- Create tasks in AgentRQ workspaces, assign to agents, track execution status.
8. **Artifact Management** -- Commit generated artifacts to Git with traceability to originating tasks.
9. **Knowledge Graph Update** -- Re-ingest the repository after changes, detect drift, update the graph.
10. **CLI Interface** -- All operations available through command-line interface.

### Non-Functional Requirements

1. **Local-First** -- Core operations must work without cloud connectivity.
2. **Offline-Capable** -- LLM inference via local Ollama for offline operation.
3. **Extensible** -- Plugin system for LLM providers, storage backends, and output formats.
4. **Auditable** -- Every operation produces an audit record with provenance.
5. **Composable** -- CLI commands should work in shell pipelines and automation scripts.

## Open Questions

- What is the exact SynthScript grammar and file format?
- How does the system handle circular dependencies in the knowledge graph?
- What is the failure recovery strategy when an AgentRQ task fails?
- How are conflicting agent outputs resolved during review?
- What is the performance profile for large repositories with thousands of nodes?

## Assumptions

- The target repository is a Git repository with a conventional structure.
- Documentation is written in Markdown with consistent front-matter.
- LLM providers are available via API or local inference.
- AgentRQ is deployed and accessible via MCP.
- Users are comfortable with command-line interfaces.

## Risks

- LLM output quality may vary, requiring human-in-the-loop review.
- Knowledge graph parsing of arbitrary Markdown may produce inconsistent results.
- SynthScript grammar design may need iteration as use cases emerge.
- AgentRQ MCP protocol changes could require integration updates.

## Acceptance Criteria

The system is acceptable when:

1. It can read an existing Git repository and produce a knowledge graph.
2. It can generate a complete specification from the graph.
3. It can decompose the specification into executable tasks.
4. It can submit tasks to AgentRQ and track execution.
5. It can regenerate documentation after implementation.
6. It can update the knowledge graph with new artifacts.
7. All CLI commands complete within defined performance thresholds.
8. The system operates without cloud dependencies (using Ollama for inference).

See [docs/spec.md](../spec.md) for the full success criteria.
