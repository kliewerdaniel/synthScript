# SpecWeave AgentRQ

A semantic operating system that transforms a knowledge graph into executable software specifications — no more prompting LLMs directly.

## Overview

```
Knowledge Graph → SynthScript → SpecWeave Compiler → Planning Documents
→ Execution Graph → AgentRQ → Coding Agents → Artifacts → Knowledge Graph Update
```

The pipeline reads a repository, builds a knowledge graph from its documentation and source code, generates a structured specification (SynthScript), compiles it into planning documents, decomposes those plans into executable tasks, dispatches them to AgentRQ-managed agents, collects artifacts, and feeds them back into the knowledge graph — closing the loop.

See [docs/vision.md](docs/vision.md) for the full philosophy and [spec.md](spec.md) for the defining specification.

## Installation

```bash
pip install -e .
```

Requires Python 3.11+.

## Quick Start

```bash
# Ingest markdown files and build the knowledge graph
specweave ingest ./docs

# Export the graph for inspection
specweave graph export -f json -o knowledge/graph/export.json

# Compile the graph into a SynthScript specification
specweave compile -o specifications/synthscript.json

# Generate planning documents and execution graph
specweave plan -s specifications/synthscript.json -o specifications/plan.json

# Run the full pipeline (ingest → compile → plan → execute → commit)
specweave run ./docs
```

## CLI Commands

| Command | Description |
|---|---|
| `specweave ingest PATH` | Parse markdown files into a knowledge graph |
| `specweave graph export` | Export the graph as JSON |
| `specweave graph stats` | Show node/edge counts by type |
| `specweave compile` | Compile the graph into SynthScript |
| `specweave plan` | Generate planning documents and execution graph |
| `specweave run PATH` | Execute the full end-to-end pipeline |
| `specweave agent list` | List registered execution agents |
| `specweave agent register` | Register a new agent |

## Architecture

The system has five layers:

| Layer | Responsibility | Key Components |
|---|---|---|
| **Knowledge Layer** | Store and query typed nodes and relationships | Knowledge graph, vector store, markdown parser |
| **Specification Layer** | Produce structured specifications from graph state | SynthScript parser, SpecWeave compiler |
| **Planning Layer** | Generate planning artifacts and execution DAGs | Planning document generator, execution graph builder |
| **Execution Layer** | Dispatch tasks to agents via AgentRQ | AgentRQ client, agent manager |
| **Feedback Layer** | Regenerate docs and update the knowledge graph | Artifact processor, documentation generator |

See [docs/architecture/overview.md](docs/architecture/overview.md) for details.

## Project Structure

```
├── docs/                 # Canonical documentation (source of truth)
├── src/                  # Application source code
│   ├── cli/              # CLI entry points and commands
│   ├── models/           # Data model definitions
│   ├── knowledge/        # Knowledge graph engine and markdown parser
│   ├── synthscript/      # SynthScript parser and SpecWeave compiler
│   ├── planning/         # Planning document generator and execution graph builder
│   ├── execution/        # AgentRQ client and agent manager
│   ├── artifacts/        # Artifact processor and documentation generator
│   ├── events/           # In-process event bus
│   └── plugins/          # Plugin system and built-in implementations
├── schemas/              # JSON Schema definitions for core data types
├── spec.md               # Project specification
├── project/              # Project configuration
├── agentrq/              # Vendored AgentRQ library
└── specweave/            # Vendored SpecWeave library
```

## Design Principles

- **Specification-first**: Every planning artifact is generated before any implementation begins.
- **Local-first**: All pipelines run locally via Ollama; no cloud dependency required.
- **CLI-first**: No user interface. All interaction is through command-line tools.
- **Closed loop**: The knowledge graph updates itself after every execution cycle.

## Documentation

The full documentation tree lives in `docs/`:

- [Vision](docs/vision.md)
- [Architecture](docs/architecture/overview.md)
- [Roadmap](docs/roadmap.md)
- [Requirements](docs/requirements/functional.md)
- [Specifications](docs/specifications/knowledge_graph.md)
- [Planning](docs/planning/mvp.md)

## License

MIT
