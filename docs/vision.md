# Vision

SpecWeave AgentRQ is a semantic operating system that transforms a knowledge graph into executable work. It is not another AI agent framework. Rather than prompting LLMs directly, the system generates structured specifications that become coordinated agent tasks executed through AgentRQ.

## Philosophy

The specification is the source of truth. Code is a downstream artifact derived from specifications. If the code disagrees with the specification, the specification wins: regenerate from the spec rather than patching the code. This discipline produces living, self-verifying documentation that evolves with the system.

## No User Interface

The system is CLI-first with zero graphical user interface. All interaction happens through terminal commands, file system operations, and Git workflows. This keeps the system composable, scriptable, and amenable to automation pipelines.

## The Cycle

The core loop that drives the system:

```
Knowledge Graph
    |
    v
SynthScript (structured specification language)
    |
    v
SpecWeave Compiler (self-verifying, multi-gate compilation)
    |
    v
Execution Graph (task dependency and lifecycle model)
    |
    v
AgentRQ (agent-human collaboration platform via MCP)
    |
    v
Coding Agents (LLM-powered agents executing tasks)
    |
    v
Artifacts (generated code, tests, documentation)
    |
    v
Knowledge Graph Update (feedback cycle closes the loop)
```

### 1. Knowledge Graph

The system begins by ingesting an existing Git repository -- documentation, source code, and configuration -- into a structured knowledge graph. The graph captures node types (Specification, Requirement, Task, Feature, Bug, Concept, Persona, Agent, Document, and more) and relationship types (depends_on, implements, references, generated_from, assigned_to, reviewed_by, blocks, contains, extends, updates).

See [docs/specifications/knowledge_graph.md](../specifications/knowledge_graph.md) and [docs/architecture/knowledge_graph.md](../architecture/knowledge_graph.md).

### 2. SynthScript

SynthScript is the structured specification language that bridges human-authored documentation and machine-readable knowledge representations. It defines the grammar for expressing software specifications that can be compiled by SpecWeave.

### 3. SpecWeave Compiler

The SpecWeave compiler processes SynthScript specifications through a multi-stage verification pipeline. It validates completeness, checks internal consistency, resolves dependencies, verifies constraints, confirms architectural coherence, and assesses readiness for code generation. The compiler enforces that the specification is self-consistent before any downstream work begins.

See [docs/architecture/components.md](../architecture/components.md).

### 4. Execution Graph

The compiled specification becomes an execution graph -- a directed acyclic graph of tasks with dependencies, assignments, and lifecycle states. Each node in the execution graph represents a unit of work with a defined lifecycle: Planning, Assignment, Execution, Review, Approval, Merge, Publication, and Knowledge Update.

See [docs/architecture/execution_graph.md](../architecture/execution_graph.md).

### 5. AgentRQ

AgentRQ is the agent-human collaboration platform that manages workspaces, queues, agent registration, task execution, human approval, notifications, audit history, retry behavior, and failure recovery. The execution graph is decomposed into AgentRQ tasks, each assigned to an agent via MCP (Model Context Protocol).

See [docs/architecture/agent_pipeline.md](../architecture/agent_pipeline.md).

### 6. Coding Agents

Coding agents (powered by LLMs via providers such as OpenAI, Anthropic, or local Ollama) receive tasks from AgentRQ, execute them against the repository, and report results. Each agent operates within defined personas with specific responsibilities, tools, graph visibility, output formats, and review criteria.

See [docs/personas/](../personas/) for persona definitions.

### 7. Artifacts

Agents produce artifacts: source code, tests, documentation, configuration files. These are committed to the repository via Git, maintaining a complete audit trail.

### 8. Knowledge Graph Update

After artifacts are merged, the system re-ingests the updated repository, updates the knowledge graph with new nodes and relationships, and detects drift between the specification and the implementation. This closes the loop and enables continuous, self-improving specification management.

## Design Tenets

- **Specifications before code.** Generate every planning artifact before any implementation begins.
- **Documentation as truth.** The documentation tree is the canonical source from which all code derives.
- **Closed-loop evolution.** Every implementation cycle feeds back into the knowledge graph, enabling the system to improve its own specifications.
- **Offline-capable.** Local-first architecture with Ollama support ensures no cloud dependency for core operations.
- **Pluggable providers.** LLM providers, graph databases, vector stores, and documentation generators are defined as extension points.
