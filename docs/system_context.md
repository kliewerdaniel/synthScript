# System Context

## Context Diagram

```
+-------------------+         +-------------------+
|                   |  reads  |                   |
|   Git Repository  |<--------|  SpecWeave        |
|   (source of      |  writes |  AgentRQ System   |
|    truth for      |-------->|                   |
|    artifacts)     |  commits|                   |
|                   |         |                   |
+-------------------+         +---------+---------+
                                        |
                          +-------------+-------------+
                          |             |             |
                          v             v             v
                   +----------+  +----------+  +-----------+
                   | OpenAI   |  | Anthropic|  | Ollama    |
                   | (cloud   |  | (cloud   |  | (local    |
                   |  LLM)    |  |  LLM)    |  |  LLM)     |
                   +----------+  +----------+  +-----------+
                          ^
                          |
                   +------+------+
                   |             |
                   v             v
            +----------+   +-----------+
            | AgentRQ   |   | File      |
            | (MCP via  |   | System    |
            |  HTTP)    |   | (local    |
            +----------+   |  markdown)|
                           +-----------+
```

## External Systems

### Git Repository

- **Direction:** Bidirectional
- **Data flow:** The system reads the repository to build the knowledge graph. The system writes artifacts back to the repository via Git commits.
- **Protocol:** Git CLI
- **Auth:** Local filesystem access, SSH keys, or HTTPS credential helpers

### OpenAI (LLM Provider)

- **Direction:** Outbound
- **Data flow:** The system sends prompt requests to OpenAI's API for coding agent tasks, specification generation, and documentation writing.
- **Protocol:** HTTPS REST API
- **Auth:** API key
- **Boundary:** Optional -- the system falls back to local Ollama when cloud providers are unavailable

### Anthropic (LLM Provider)

- **Direction:** Outbound
- **Data flow:** The system sends prompt requests to Anthropic's API.
- **Protocol:** HTTPS REST API
- **Auth:** API key
- **Boundary:** Optional -- pluggable alongside OpenAI

### Ollama (Local LLM)

- **Direction:** Outbound (to localhost)
- **Data flow:** The system sends inference requests to Ollama running on localhost for offline-capable operation.
- **Protocol:** HTTP REST API (localhost)
- **Auth:** None (localhost)
- **Boundary:** Required for offline mode; used as fallback when cloud providers are unavailable

### AgentRQ

- **Direction:** Outbound
- **Data flow:** The system creates workspaces and tasks in AgentRQ, assigns tasks to agents, monitors execution status, and receives notifications.
- **Protocol:** MCP over HTTP (SSE for notifications)
- **Auth:** Workspace-specific MCP tokens
- **Boundary:** AgentRQ manages task queues and agent coordination; the system is a client

### File System (Local)

- **Direction:** Bidirectional
- **Data flow:** The system reads and writes Markdown documents to the local file system for the knowledge graph, planning documents, specifications, and artifacts.
- **Protocol:** POSIX file I/O
- **Auth:** Local filesystem permissions

## System Boundary

The SpecWeave AgentRQ system itself is a CLI application running on the local machine. It is the orchestrator that connects the external systems above. The system does not expose its own network API (no web server, no REST API). All interactions are triggered through CLI commands.

## Data Flow Scenarios

### Ingestion Flow

1. User runs CLI ingest command pointing to a Git repository
2. System reads the repository from disk (File System)
3. System parses Markdown documents and source code
4. System constructs knowledge graph in memory and persists to file
5. System optionally requests LLM (OpenAI/Anthropic/Ollama) assistance for entity extraction

### Execution Flow

1. User runs CLI plan command
2. System generates SynthScript from knowledge graph
3. System compiles via SpecWeave (may use local LLM for verification)
4. System produces planning documents (File System)
5. System builds execution graph
6. System creates tasks in AgentRQ via MCP
7. AgentRQ dispatches tasks to coding agents
8. Coding agents use LLM providers to execute tasks
9. Agents commit artifacts to Git Repository
10. System re-ingests and updates knowledge graph

See the [architecture](architecture.md) for layer details and [vision](vision.md) for the full cycle.
