# Constraints

## No User Interface

The system provides no graphical user interface. All interaction occurs through a command-line interface (CLI). This constraint ensures composability, scriptability, and suitability for automation pipelines. The CLI must support piping, redirection, and integration with standard Unix workflows.

## CLI-First

Every operation the system performs must be accessible from the terminal. Configuration is via command-line arguments, environment variables, and configuration files (YAML or JSON). The CLI is the primary and only user-facing surface.

## Markdown as Interchange Format

All system inputs and outputs use Markdown as the canonical interchange format. The knowledge graph is built from Markdown documents. Planning documents, specifications, and task definitions are written in Markdown. Artifacts are committed as Markdown. This constraint ensures human readability and tool-agnostic interchange.

## Local-First

The system must operate without mandatory cloud dependencies. Core functionality -- repository ingestion, knowledge graph construction, specification generation, task planning -- runs entirely on the local machine. Cloud services (LLM APIs) are optional and pluggable.

## Git as Source of Truth for Artifacts

All generated artifacts -- source code, tests, documentation, configuration -- are committed to a Git repository. Git is the authoritative record of what was generated, when, and by which agent. Each commit includes a reference to the originating task for full traceability.

## Offline-Capable via Ollama

The system must support fully offline operation through local LLM inference via Ollama. When cloud LLM providers are unavailable or unwanted, the system falls back to local models. This constraint ensures the system can operate in air-gapped environments, on personal machines without internet, and without recurring API costs.

## Additional Constraints

- **No telemetry** -- The system must not phone home or collect usage data.
- **Filesystem-based trust** -- Authentication uses local filesystem identities, not OAuth or passwords (consistent with SpecWeave's trust model).
- **GBNF grammar enforcement** -- LLM output must be constrained to valid JSON schemas where applicable.
- **Audit trail** -- Every significant operation produces an immutable audit record.
- **Deterministic compilation** -- Given the same inputs, the SpecWeave compiler should produce the same outputs (modulo LLM variability).

See [spec.md](../spec.md) for the project specification and [requirements.md](requirements.md) for detailed requirements.
