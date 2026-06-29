# Goals

## Primary Goals

The system must be able to:

1. **Read an existing Git repository.** Ingest the repository structure, parse documentation files and source code, and extract meaningful semantic content.

2. **Build a knowledge graph from documentation and source code.** Construct a graph of typed nodes (Specification, Requirement, Task, Feature, Bug, Concept, Document, and others) connected by typed relationships (depends_on, implements, references, contains, and others). The graph is the unified semantic model of the project.

3. **Generate a complete implementation specification using SpecWeave.** From the knowledge graph, produce structured SynthScript specifications that pass SpecWeave's verification gates: completeness, consistency, dependency resolution, constraint satisfaction, coherence, and readiness.

4. **Decompose that specification into executable tasks.** Transform the verified specification into a directed acyclic graph of tasks, each with defined dependencies, lifecycle states, acceptance criteria, and agent assignments.

5. **Submit those tasks to AgentRQ-managed agents.** Create tasks in AgentRQ workspaces via MCP, assign them to registered agents, and manage queue state.

6. **Track execution, approvals, and completion.** Monitor task status through AgentRQ's notification system. Insert human approval checkpoints at configurable stages. Handle task completion, failure, and retry.

7. **Regenerate documentation after implementation.** After tasks complete and artifacts are committed, regenerate the documentation tree to reflect the current state of the project.

8. **Feed the updated artifacts back into the knowledge graph.** Re-ingest the updated repository, update graph nodes and relationships, detect drift between specification and implementation, and enable continuous self-improvement of the specification.

## Design Goals

- **Separation of concerns.** Clear boundaries between vision, architecture, requirements, specifications, and implementation planning.
- **Canonical documentation.** Documentation is the project's source of truth. Code generation derives from specifications rather than bypassing them.
- **Closed-loop evolution.** Every implementation cycle improves the knowledge graph, creating a self-improving system.
- **Pluggable infrastructure.** LLM providers, storage backends, and output formats are defined as extension points.

## Success Criteria

The application succeeds when it can complete the full cycle -- from repository ingestion through knowledge graph update -- without manual intervention beyond human approval checkpoints.

See the [vision](vision.md) for the full cycle description and [spec.md](../spec.md) for the definitive success criteria.
