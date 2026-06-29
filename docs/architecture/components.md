# Components

## Knowledge Graph

- **Responsibility**: Store and query typed nodes and relationships. Maintain the canonical source of truth for all project knowledge.
- **Inputs**: Parsed markdown documents, artifacts from the feedback loop, manual CLI commands.
- **Outputs**: Graph queries (node lookups, relationship traversal, semantic search via vector embeddings).
- **Dependencies**: Graph database (local-first, file-based), vector store (embeddings model via Ollama).
- **See**: [knowledge_graph.md](knowledge_graph.md), [data_model.md](data_model.md).

## SynthScript Parser

- **Responsibility**: Read knowledge graph state and produce an intermediate structured specification (SynthScript). The parser translates graph nodes and edges into a formal specification language.
- **Inputs**: Knowledge graph query results, node content, relationship topology.
- **Outputs**: SynthScript documents (structured YAML/JSON).
- **Dependencies**: Knowledge Graph, SynthScript schema.
- **See**: [data_model.md](data_model.md) for the SynthScript structure.

## SpecWeave Compiler

- **Responsibility**: Compile SynthScript into planning documents — requirements, tasks, milestones, implementation plans, acceptance criteria, and test specifications.
- **Inputs**: SynthScript documents.
- **Outputs**: Planning documents (markdown files in `docs/planning/`, `docs/requirements/`, `docs/specifications/`).
- **Dependencies**: SynthScript Parser.
- **See**: [execution_graph.md](execution_graph.md) for how plans become executable work.

## Planning Document Generator

- **Responsibility**: Generate structured planning documents from compiled specifications. Ensures every planning artifact exists before execution begins.
- **Inputs**: SpecWeave Compiler output.
- **Outputs**: `docs/planning/phase_*.md`, `docs/planning/mvp.md`, `docs/planning/risks.md`, etc.
- **Dependencies**: SpecWeave Compiler.

## Execution Graph Builder

- **Responsibility**: Decompose planning documents into a directed acyclic graph of executable tasks with dependencies, assignments, and approval gates.
- **Inputs**: Planning documents.
- **Outputs**: Execution graph (a directed acyclic graph of Task nodes with edges for depends_on, blocks, assigned_to, reviewed_by).
- **Dependencies**: Planning Document Generator.
- **See**: [execution_graph.md](execution_graph.md), [state_machine.md](state_machine.md).

## AgentRQ Client

- **Responsibility**: Interface with AgentRQ for workspace management, queue operations, agent registration, task submission, and result retrieval.
- **Inputs**: Tasks from the execution graph.
- **Outputs**: Task submissions to AgentRQ queues, execution results.
- **Dependencies**: AgentRQ system, Execution Graph Builder.
- **See**: [agent_pipeline.md](agent_pipeline.md).

## Agent Manager

- **Responsibility**: Register agent types, route tasks to appropriate agents, manage retry behavior, failure recovery, and audit history.
- **Inputs**: Task assignments, agent availability, execution results.
- **Outputs**: Task state updates, agent notifications, audit records.
- **Dependencies**: AgentRQ Client, knowledge graph (for agent definitions).
- **See**: [agent_pipeline.md](agent_pipeline.md), docs/agents/.

## Artifact Processor

- **Responsibility**: Process artifacts produced by agents — validate output structure, extract metadata, store artifacts, and trigger knowledge graph updates.
- **Inputs**: Agent execution results (files, documents, code).
- **Outputs**: Structured artifacts stored in `docs/`, knowledge graph update events.
- **Dependencies**: Agent Manager.

## Documentation Generator

- **Responsibility**: Regenerate project documentation after implementation cycles. Produces updated markdown for all `docs/` paths.
- **Inputs**: Knowledge graph state, artifacts.
- **Outputs**: Updated documentation files.
- **Dependencies**: Artifact Processor, Knowledge Graph.
- **See**: [event_flow.md](event_flow.md) for the regeneration cycle.

## Component Dependency Graph

```
Knowledge Graph
  |-- SynthScript Parser
       |-- SpecWeave Compiler
            |-- Planning Document Generator
                 |-- Execution Graph Builder
                      |-- AgentRQ Client
                           |-- Agent Manager
                                |-- Artifact Processor
                                     |-- Documentation Generator
                                          |-- Knowledge Graph (update)
```
