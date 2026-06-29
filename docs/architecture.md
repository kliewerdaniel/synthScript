# Architecture

For detailed architecture documentation, see the [docs/architecture/](architecture/) directory, which contains:

- [overview.md](architecture/overview.md) -- Architecture overview
- [components.md](architecture/components.md) -- Component descriptions
- [execution_graph.md](architecture/execution_graph.md) -- Execution graph model
- [knowledge_graph.md](architecture/knowledge_graph.md) -- Knowledge graph schema
- [agent_pipeline.md](architecture/agent_pipeline.md) -- Agent pipeline and MCP integration
- [event_flow.md](architecture/event_flow.md) -- Event-driven data flow
- [data_model.md](architecture/data_model.md) -- Core data models
- [state_machine.md](architecture/state_machine.md) -- System state machine
- [directory_structure.md](architecture/directory_structure.md) -- Repository directory structure

## High-Level Layers

### Knowledge Graph

The foundation layer. Ingests markdown documents and source code from a Git repository, parses them into structured knowledge, and maintains a graph of typed nodes and relationships. The graph serves as the unified semantic model that all downstream processes read from and write to.

See the [vision](vision.md) for the full cycle description. See [docs/specifications/knowledge_graph.md](specifications/knowledge_graph.md) and [docs/architecture/knowledge_graph.md](architecture/knowledge_graph.md).

### SynthScript

A structured specification language that sits between human-readable markdown and machine-compilable representations. SynthScript specifications are generated from the knowledge graph and are the input to the SpecWeave compiler.

### SpecWeave Compiler

The verification engine. Receives SynthScript specifications and runs them through a multi-stage pipeline: completeness checking, consistency validation, dependency resolution, constraint satisfaction, coherence verification, and readiness assessment. A specification must pass all gates before it proceeds to execution planning.

See [docs/architecture/components.md](architecture/components.md) and the [spec.md](../spec.md) architecture section.

### Planning Documents

The compiler produces structured planning documents that define requirements, tasks, milestones, implementation plans, acceptance criteria, and tests. These documents are written to the `docs/planning/` directory and serve as the bridge between specification and execution.

See [docs/planning/](planning/).

### Execution Graph

A directed acyclic graph of tasks derived from planning documents. Each task node carries its lifecycle state, dependencies, assigned agent, and acceptance criteria. The execution graph orchestrates the order of work and ensures that dependencies are satisfied before a task begins.

See [docs/architecture/execution_graph.md](architecture/execution_graph.md).

### AgentRQ

The execution platform. AgentRQ manages workspaces, queues, agent registration, and real-time task dispatch via MCP. The execution graph is translated into AgentRQ tasks, each assigned to a registered agent. Human approval checkpoints are inserted at configurable stages.

See [docs/architecture/agent_pipeline.md](architecture/agent_pipeline.md) and [docs/agents/](agents/).

### Coding Agents

LLM-powered agents that execute tasks. Each agent operates within a defined [persona](../personas/) that specifies its responsibilities, available tools, graph visibility, output formats, and review criteria. Agents connect to AgentRQ via MCP and receive tasks from their workspace queue.

See [docs/personas/](personas/).

### Artifacts

The outputs of task execution: source code, tests, documentation, configuration, and other deliverables. Artifacts are committed to the repository via Git, updating the knowledge graph and closing the feedback loop.

See the [vision](vision.md) for the full lifecycle.

## Data Flow Summary

```
Markdown documents
    |
    v
Knowledge Graph (parsing and relationship extraction)
    |
    v
SynthScript (structured specification generation)
    |
    v
SpecWeave Compiler (verification gates 1-6)
    |
    v
Planning Documents (requirements, tasks, milestones)
    |
    v
Execution Graph (task DAG with lifecycle states)
    |
    v
AgentRQ (workspace queue, MCP dispatch)
    |
    v
Coding Agents (task execution via LLM personas)
    |
    v
Artifacts (code, tests, docs committed via Git)
    |
    v
Knowledge Graph Update (re-ingestion, drift detection)
```

## External Integrations

- **LLM Providers:** OpenAI, Anthropic, Ollama (pluggable via extension points)
- **AgentRQ:** Task management and agent coordination via MCP
- **Git:** Source of truth for artifacts
- **File System:** All intermediate documents are persisted as markdown files

See [system_context.md](system_context.md) for boundary definitions.
