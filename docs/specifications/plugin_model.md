# Plugin Model

The plugin system provides extension points for swapping implementations of core infrastructure. All plugins are loaded at workspace startup (see [workspace_model.md](workspace_model.md)) and registered in a central plugin registry. The system ships with default plugins for every extension point; custom plugins can be provided via configuration.

## Plugin Interface Specification

Every plugin implements a base interface defined in Python (the reference implementation language) as a Protocol class. Plugins are loaded via Python entry points or explicit path configuration.

### Base Plugin Interface

```python
class Plugin(Protocol):
    """All plugins implement this interface."""

    name: str
    """Unique plugin name."""

    version: str
    """Semantic version."""

    def initialize(self, config: dict) -> None:
        """Called once at registration time with plugin-specific config."""
        ...

    def health(self) -> dict:
        """Return {status: ok|degraded|down, ...}."""
        ...
```

## Extension Points

### 1. LLM Providers

```python
class LLMProvider(Plugin):
    """Generate text completions from a language model."""

    def complete(self, prompt: str, model: str, **kwargs) -> str:
        """Send a prompt to the model and return the response text."""
        ...

    def complete_stream(self, prompt: str, model: str, **kwargs) -> Iterator[str]:
        """Streaming variant. Yields response tokens as they arrive."""
        ...
```

**Built-in implementations:**

| Plugin | Provider | Notes |
|---|---|---|
| `llm-ollama` | Ollama | Default. Local-first, works offline. |
| `llm-openai` | OpenAI | Requires API key in config. |
| `llm-anthropic` | Anthropic | Requires API key in config. |

**Config example:**

```json
{
  "provider": "llm-openai",
  "model": "gpt-4o",
  "api_key": "${OPENAI_API_KEY}",
  "temperature": 0.2
}
```

### 2. Graph Databases

```python
class GraphDatabase(Plugin):
    """Backing store for the knowledge graph."""

    def get_node(self, id: str) -> dict | None: ...
    def find_nodes(self, type: str, filters: dict) -> list[dict]: ...
    def add_node(self, node: dict) -> str: ...
    def update_node(self, id: str, fields: dict) -> str: ...
    def add_edge(self, edge: dict) -> str: ...
    def query(self, query: str) -> list[dict]: ...
```

See [knowledge_graph.md](knowledge_graph.md) for the full query interface.

**Built-in implementations:**

| Plugin | Description |
|---|---|
| `graph-json` | File-based JSON storage. Default for Phase 1. |
| `graph-neo4j` | Neo4j Aura or self-hosted. Planned for Phase 2. |
| `graph-memory` | In-memory store for testing. |

### 3. Vector Databases

```python
class VectorDatabase(Plugin):
    """Store and retrieve vector embeddings."""

    def upsert(self, id: str, vector: list[float], metadata: dict) -> None: ...
    def search(self, vector: list[float], top_k: int) -> list[dict]: ...
    def delete(self, id: str) -> None: ...
```

**Built-in implementations:**

| Plugin | Description |
|---|---|
| `vector-chroma` | ChromaDB. Default for local development. |
| `vector-pinecone` | Pinecone. Cloud-based, requires API key. |
| `vector-memory` | In-memory store for testing. |

### 4. Embeddings Providers

```python
class EmbeddingsProvider(Plugin):
    """Generate vector embeddings from text."""

    def embed(self, text: str) -> list[float]: ...
    def embed_batch(self, texts: list[str]) -> list[list[float]]: ...
```

**Built-in implementations:**

| Plugin | Notes |
|---|---|
| `embed-ollama` | Uses Ollama embedding models (nomic-embed-text, etc.). Default. |
| `embed-openai` | Uses OpenAI embedding API. |
| `embed-fastembed` | Local embedding via FastEmbed. |

### 5. Documentation Generators

```python
class DocGenerator(Plugin):
    """Generate documentation from graph state."""

    def generate(self, source: str, output_dir: str, config: dict) -> list[str]:
        """Generate docs and return list of file paths created."""
        ...
```

**Built-in implementations:**

| Plugin | Description |
|---|---|
| `docgen-mkdocs` | Generates mkdocs.yml and markdown files. Default. |
| `docgen-custom` | User-provided generator with full control. |

### 6. Testing Frameworks

```python
class TestingFramework(Plugin):
    """Execute tests and return results."""

    def run(self, paths: list[str], config: dict) -> dict:
        """Run tests and return {passed, failed, skipped, errors, output}."""
        ...
```

**Built-in implementations:**

| Plugin | Description |
|---|---|
| `test-pytest` | Python pytest runner. |
| `test-node` | Node.js test runner (vitest, jest). |

### 7. Deployment Targets

```python
class DeploymentTarget(Plugin):
    """Deploy artifacts to an environment."""

    def deploy(self, artifacts: list[str], environment: str, config: dict) -> dict:
        """Deploy and return {url, version, status}."""
        ...
```

**Built-in implementations:**

| Plugin | Description |
|---|---|
| `deploy-local` | Copies artifacts to a local directory. |
| `deploy-ghpages` | Deploys to GitHub Pages. |
| `deploy-custom` | User-provided deployment script. |

## Plugin Configuration

Plugins are configured in the workspace config (see [workspace_model.md](workspace_model.md)) under the `plugins` key:

```json
{
  "plugins": {
    "llm": { "name": "llm-ollama", "config": { "model": "llama3" } },
    "graph": { "name": "graph-json", "config": { "path": "knowledge/" } },
    "vector": { "name": "vector-chroma", "config": { "path": "data/chroma" } },
    "embeddings": { "name": "embed-ollama", "config": { "model": "nomic-embed-text" } },
    "docs": { "name": "docgen-mkdocs", "config": { "site_name": "SpecWeave AgentRQ" } },
    "test": { "name": "test-pytest", "config": {} },
    "deploy": { "name": "deploy-local", "config": { "path": "dist/" } }
  }
}
```

## Cross-References

- LLM providers are used by agents; see [persona_model.md](persona_model.md)
- Graph database plugins implement the query interface in [knowledge_graph.md](knowledge_graph.md)
- Vector databases support semantic search in the knowledge graph; see [knowledge_graph.md](knowledge_graph.md)
- Workspace config selects the active plugins; see [workspace_model.md](workspace_model.md)
- Execution dispatch routes to the configured LLM provider; see [execution_model.md](execution_model.md)
