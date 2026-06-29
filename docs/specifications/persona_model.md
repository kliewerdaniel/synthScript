# Persona Model

A persona defines a role that an agent can adopt. It governs what the agent is responsible for, what tools it can use, what parts of the knowledge graph it can read and write, what output formats it must produce, and what criteria its work is judged against.

## Persona Definition Format

Personas are stored as nodes in the knowledge graph (type `Persona` per [graph_nodes.md](graph_nodes.md)) and also as Markdown files in `docs/personas/`. The graph node is the canonical definition; the Markdown file is a human-readable rendering.

### Schema

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | Unique persona name |
| `description` | string | Yes | One-line summary |
| `responsibilities` | string[] | Yes | List of duties this persona performs |
| `tools` | string[] | Yes | Tools the persona is permitted to invoke |
| `graph_visibility` | object | Yes | Read/write permissions per node/edge type |
| `output_formats` | string[] | Yes | Acceptable output formats (markdown, json, yaml, code) |
| `review_criteria` | string[] | Yes | Dimensions along which this persona's output is evaluated |
| `file_path` | string | No | Path to the human-readable persona document |

### Graph Visibility

The `graph_visibility` field is an object with two keys:

- **`read`**: Array of node type wildcards (`"*"` means all types) the persona can query.
- **`write`**: Array of node types the persona can create or modify.

Edge visibility is derived: if a persona can read both the source and target node types of an edge, it can read the edge. If it can write to either the source or target type, it can create edges of types that connect those types.

### Tools

Tools listed in the `tools` array are drawn from the [plugin_model.md](plugin_model.md) registry. Built-in tools include:

- `specweave` -- Compile specifications and generate planning documents
- `agentrq` -- Dispatch tasks to agents
- `ollama` -- Invoke local LLM
- `git` -- Commit, branch, merge
- `filesystem` -- Read/write files in the repository
- `web` -- Fetch web resources
- `search` -- Search the knowledge graph

### Review Criteria

Each persona defines the criteria that a reviewer (see [approval_model.md](approval_model.md)) uses to evaluate its output. Common criteria include:

- **Completeness** -- All required sections and fields are present.
- **Correctness** -- Facts and assertions are accurate.
- **Consistency** -- No contradictions with existing graph state.
- **Clarity** -- Language is precise and unambiguous.
- **Feasibility** -- Proposed work is implementable with available tools and time.

### Example: Software Architect Persona

```json
{
  "name": "Software Architect",
  "description": "Designs system architecture and approves specifications.",
  "responsibilities": [
    "Design system architecture",
    "Review and approve specifications",
    "Set technical direction and standards",
    "Identify risks and constraints"
  ],
  "tools": ["specweave", "ollama", "search", "git"],
  "graph_visibility": {
    "read": ["*"],
    "write": ["Specification", "Requirement", "Concept", "Document"]
  },
  "output_formats": ["markdown", "json", "mermaid"],
  "review_criteria": [
    "Architectural consistency with existing design",
    "Technical feasibility",
    "Completeness of specification",
    "Risk identification"
  ]
}
```

## Built-in Personas

These personas are defined in the system and have corresponding files in `docs/personas/`:

| Persona | File | Primary Responsibility |
|---|---|---|
| Software Architect | `docs/personas/software_architect.md` | Architecture design and spec approval |
| Technical Writer | `docs/personas/technical_writer.md` | Documentation generation |
| Research Scientist | `docs/personas/research_scientist.md` | Knowledge discovery and synthesis |
| Marketing Writer | `docs/personas/marketing_writer.md` | External-facing content |
| Project Manager | `docs/personas/project_manager.md` | Task tracking and milestone management |
| Reviewer | `docs/personas/reviewer.md` | Quality assurance and approval |

## Agent Instantiation

An Agent (see [graph_nodes.md](graph_nodes.md)) instantiates a Persona by referencing its `persona_id`. A single persona may be instantiated by multiple agents. The agent inherits the persona's tools, visibility, output formats, and review criteria. Agent-specific configuration (model, provider, capabilities) is set at the agent level, not the persona level.

## Cross-References

- Persona nodes in the knowledge graph are defined in [graph_nodes.md](graph_nodes.md)
- Persona Markdown files live in [docs/personas/](../personas/)
- Agent behavior and task assignment are specified in [task_model.md](task_model.md)
- Approval workflows use the `reviewed_by` relationship; see [approval_model.md](approval_model.md)
- Tool extensions are configured via the plugin system in [plugin_model.md](plugin_model.md)
- Workspaces scope which agents and personas are active; see [workspace_model.md](workspace_model.md)
