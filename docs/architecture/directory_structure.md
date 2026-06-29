# Directory Structure

```
specweaveagentrq/
|
|-- project/                   # Top-level project configuration and metadata
|   |-- constitution.md        # Project constitution (values, principles, rules)
|   |-- .env                   # Environment variables (local configuration)
|
|-- docs/                      # All documentation (the canonical source of truth)
|   |-- README.md              # Project overview and quickstart
|   |-- vision.md              # Project vision and long-term direction
|   |-- architecture.md        # High-level architecture summary
|   |-- roadmap.md             # Roadmap milestones and timeline
|   |-- requirements.md        # Consolidated requirements overview
|   |-- constraints.md         # Project constraints and limitations
|   |-- goals.md               # Project goals
|   |-- non_goals.md           # Explicit non-goals
|   |-- system_context.md      # System context diagram and boundaries
|   |
|   |-- architecture/          # Architecture documentation (this directory)
|   |   |-- overview.md        # Five-layer architecture overview
|   |   |-- components.md      # Component descriptions and dependencies
|   |   |-- execution_graph.md # Execution graph lifecycle and node types
|   |   |-- knowledge_graph.md # Knowledge graph node and relationship types
|   |   |-- agent_pipeline.md  # Agent pipeline flow and routing
|   |   |-- event_flow.md      # Event-driven architecture catalog
|   |   |-- data_model.md      # Core data structures and relationships
|   |   |-- state_machine.md   # Task, approval, and pipeline state machines
|   |   |-- directory_structure.md  # This file
|   |
|   |-- planning/              # Planning documents (phases, MVP, risks)
|   |   |-- phase_1.md
|   |   |-- phase_2.md
|   |   |-- phase_3.md
|   |   |-- phase_4.md
|   |   |-- mvp.md             # MVP scope definition
|   |   |-- future_features.md # Planned features beyond MVP
|   |   |-- technical_debt.md  # Technical debt tracking
|   |   |-- risks.md           # Risk register
|   |
|   |-- specifications/        # Detailed specifications
|   |   |-- knowledge_graph.md # Knowledge graph specification
|   |   |-- graph_nodes.md     # Node type specifications
|   |   |-- graph_edges.md     # Edge type specifications
|   |   |-- persona_model.md   # Persona model specification
|   |   |-- task_model.md      # Task model specification
|   |   |-- workspace_model.md # Workspace model specification
|   |   |-- execution_model.md # Execution model specification
|   |   |-- approval_model.md  # Approval model specification
|   |   |-- plugin_model.md    # Plugin system specification
|   |
|   |-- requirements/          # Requirements documents
|   |   |-- functional.md      # Functional requirements
|   |   |-- nonfunctional.md   # Non-functional requirements
|   |   |-- performance.md     # Performance requirements
|   |   |-- security.md        # Security requirements
|   |   |-- privacy.md         # Privacy requirements
|   |   |-- deployment.md      # Deployment requirements
|   |   |-- testing.md         # Testing requirements
|   |
|   |-- agents/                # Agent type definitions
|   |   |-- architect.md       # Architect agent
|   |   |-- planner.md         # Planner agent
|   |   |-- developer.md       # Developer agent
|   |   |-- reviewer.md        # Reviewer agent
|   |   |-- documentation.md   # Documentation agent
|   |   |-- researcher.md      # Researcher agent
|   |   |-- editor.md          # Editor agent
|   |   |-- seo.md             # SEO agent
|   |
|   |-- personas/              # Persona definitions
|       |-- software_architect.md
|       |-- technical_writer.md
|       |-- research_scientist.md
|       |-- marketing_writer.md
|       |-- project_manager.md
|       |-- reviewer.md
|
|-- planning/                  # Generated planning artifacts (output)
|
|-- architecture/              # Generated architecture artifacts (output)
|
|-- specifications/            # Generated specification artifacts (output)
|
|-- requirements/              # Generated requirement artifacts (output)
|
|-- roadmap/                   # Generated roadmap artifacts (output)
|
|-- tasks/                     # Generated task definitions
|
|-- agents/                    # Generated agent configuration
|
|-- personas/                  # Generated persona configuration
|
|-- knowledge/                 # Knowledge graph storage
|   |-- graph/                 # Graph adjacency data (JSON files)
|   |-- vectors/               # Vector embeddings index
|   |-- index/                 # Inverted text index
|
|-- schemas/                   # JSON/YAML schema definitions
|   |-- graph_node.json         # GraphNode schema
|   |-- graph_edge.json         # GraphEdge schema
|   |-- synthscript.json        # SynthScript schema
|   |-- specweave_plan.json     # SpecWeavePlan schema
|   |-- execution_graph.json   # ExecutionGraph schema
|   |-- task.json              # Task schema
|   |-- artifact.json          # Artifact schema
|
|-- execution/                 # Execution graph state
|   |-- graph.json             # Current execution graph (DAG)
|   |-- logs/                  # Execution logs
|
|-- reviews/                   # Review records and audit trail
|   |-- pending/               # Reviews awaiting action
|   |-- completed/             # Completed review records
|
|-- src/                       # Source code
|   |-- cli/                   # CLI entry points
|   |   |-- commands/          # Command implementations
|   |
|   |-- knowledge/             # Knowledge graph implementation
|   |   |-- graph/             # Graph storage and queries
|   |   |-- vectors/           # Vector store implementation
|   |   |-- parser/            # Markdown parser
|   |
|   |-- synthscript/           # SynthScript implementation
|   |   |-- parser/            # SynthScript Parser
|   |   |-- compiler/          # SpecWeave Compiler
|   |
|   |-- planning/              # Planning implementation
|   |   |-- generator/         # Planning Document Generator
|   |   |-- graph/             # Execution Graph Builder
|   |
|   |-- execution/             # Execution implementation
|   |   |-- agentrq/           # AgentRQ Client
|   |   |-- manager/           # Agent Manager
|   |
|   |-- artifacts/             # Artifact handling
|   |   |-- processor/         # Artifact Processor
|   |   |-- docgen/            # Documentation Generator
|   |
|   |-- events/                # Event bus implementation
|   |   |-- bus.py             # In-process event bus
|   |   |-- handlers/          # Event handler registrations
|   |
|   |-- models/                # Data model definitions
|       |-- graph.py           # GraphNode, GraphEdge
|       |-- synthscript.py     # SynthScript
|       |-- plan.py            # SpecWeavePlan
|       |-- execution.py       # ExecutionGraph
|       |-- task.py            # Task
|       |-- artifact.py        # Artifact
|
|-- spec.md                    # Project specification (this file defines the project)
|-- specweave/                 # SpecWeave library (vendored or submodule)
|-- agentrq/                   # AgentRQ library (vendored or submodule)
```
