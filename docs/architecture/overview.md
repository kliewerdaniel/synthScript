# Architecture Overview

SpecWeave AgentRQ transforms knowledge graphs into executable software specifications through a five-layer pipeline. Each layer consumes the output of the previous layer and produces structured data consumed by the next.

## Pipeline

```
Knowledge Graph
      |
      v
SynthScript
      |
      v
SpecWeave Compiler
      |
      v
Planning Documents
      |
      v
Execution Graph
      |
      v
AgentRQ
      |
      v
Coding Agents
      |
      v
Artifacts
      |
      v
Knowledge Graph Update
```

## Layers

### Knowledge Layer

The foundation of the system. A knowledge graph stores typed nodes (Books, Repositories, Specifications, Tasks, etc.) connected by typed relationships (depends_on, implements, references, etc.). A vector store provides semantic search over node content. The knowledge graph is the single source of truth from which all downstream artifacts are derived.

See [knowledge_graph.md](knowledge_graph.md) for node and relationship types.

### Specification Layer

SynthScript is an intermediate representation that describes specifications in a structured format. The SpecWeave Compiler reads SynthScript and produces planning documents: requirements, tasks, milestones, implementation plans, and acceptance criteria.

See [components.md](components.md) for the SynthScript Parser and SpecWeave Compiler.

### Planning Layer

Planning documents are decomposed into an execution graph — a directed acyclic graph of tasks with dependencies, assignments, and approval gates. The execution graph encodes the full work plan before any agent begins execution.

See [execution_graph.md](execution_graph.md) and [state_machine.md](state_machine.md) for lifecycle and state transitions.

### Execution Layer

AgentRQ manages agent queues, task dispatch, and execution. Coding agents (architect, planner, developer, reviewer, documentation, researcher, editor, seo) consume tasks from queues, execute them via LLMs, and produce artifacts.

See [agent_pipeline.md](agent_pipeline.md) for agent types and routing. See [data_model.md](data_model.md) for Task and Artifact structures.

### Feedback Layer

Artifacts produced by agents are fed back into the knowledge graph, updating existing nodes and creating new ones. This closes the loop — the knowledge graph evolves with each cycle, becoming a living, self-improving specification.

See [event_flow.md](event_flow.md) for the events that drive this cycle.

## Cross-Cutting Concerns

- **State Machines**: Every task and pipeline stage follows defined state machines with guards and side effects. See [state_machine.md](state_machine.md).
- **Events**: All layer transitions are published as events. See [event_flow.md](event_flow.md).
- **Data Structures**: Core types (GraphNode, GraphEdge, SynthScript, SpecWeavePlan, ExecutionGraph, Task, Artifact) are documented in [data_model.md](data_model.md).

## Design Principles

1. **Specification-first**: Every planning artifact is generated before any implementation begins.
2. **Local-first**: All pipelines run locally via Ollama; no cloud dependency.
3. **CLI-first**: No user interface. All interaction is through command-line tools.
4. **Closed loop**: The knowledge graph updates itself after every execution cycle, enabling iterative improvement.
