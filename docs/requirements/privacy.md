# Privacy Requirements

## 1. Local Data Processing

### PRV-01: All Processing Local by Default
All data processing for core functionality shall occur on the user's local machine, with no data transmitted to external services unless explicitly configured.

- **Acceptance Criteria:**
  - Graph ingest, build, query, export, SynthScript parsing, validation, compilation, plan generation, and task decomposition shall produce zero network traffic.
  - A network monitor (`lsof -i` or equivalent) during execution of core commands shall show no outbound connections.
  - The privacy documentation (this file) shall be printed by `specweave privacy policy`.

### PRV-02: Local LLM Option
When configured to use Ollama, the system shall communicate with the Ollama daemon over localhost only (`http://127.0.0.1:11434`).

- **Acceptance Criteria:**
  - Configuration for Ollama shall default to `http://127.0.0.1:11434`.
  - The system shall not fall back to cloud LLMs if the local Ollama endpoint is unreachable.
  - Error messages for Ollama connection failure shall suggest checking the local daemon, not alternative cloud services.

## 2. No Telemetry

### PRV-03: No Telemetry by Default
The system shall not collect, transmit, or store any usage telemetry, analytics, or crash reports without explicit user consent.

- **Acceptance Criteria:**
  - A `specweave telemetry` command shall display the current telemetry status (off by default).
  - The source code shall contain no embedded analytics SDKs or tracking pixels.
  - If telemetry is implemented in the future, it shall be opt-in only, with a clear privacy notice displayed before activation.

### PRV-04: Explicit Consent Required
If telemetry features are added, they shall require explicit opt-in via `specweave telemetry enable` after displaying what data is collected.

- **Acceptance Criteria:**
  - The `specweave telemetry enable` command shall first display a privacy notice and require confirmation.
  - Disabling shall be immediate via `specweave telemetry disable`.
  - Telemetry data shall be anonymized and contain no repository names, file paths, or user identifiers by default.

## 3. No Cloud Dependencies for Core Functionality

### PRV-05: Offline-Only Core
The core pipeline (steps 1-5 of the pipeline: Knowledge Graph through planning documents) shall have zero cloud dependencies.

- **Acceptance Criteria:**
  - Installing the package with `pip install specweave` and running core commands shall not require internet access after installation.
  - All core dependencies shall be pure Python packages from PyPI, with no online authentication required.
  - CI tests shall pass with network access disabled for the core test suite.

### PRV-06: Optional Cloud Integration
Cloud LLM providers (OpenAI, Anthropic, etc.) shall be supported only as optional plugins or configurations, never as required dependencies.

- **Acceptance Criteria:**
  - The base installation (`pip install specweave`) shall not install provider-specific SDKs.
  - Cloud providers shall be enabled via extra requirements: `pip install specweave[openai]`.
  - Cloud provider code shall be importable only when the optional dependency is installed; missing providers shall produce a clear installation hint.

## 4. Data Retention Policies

### PRV-07: Clear Data Retention Documentation
The system shall document what data is stored, where it is stored, and for how long.

- **Acceptance Criteria:**
  - `specweave privacy data` shall list all data stores (graph files, config, logs, task queues, cache) with their default locations and retention behavior.
  - The documentation shall describe whether each data store is ephemeral (cleared on exit), cache (cleared periodically), or persistent (remains until deleted).
  - This information shall also be available in the project's privacy policy document.

### PRV-08: Cache Expiration
Cached data (e.g., parsed SynthScript ASTs, compiled IR) shall have a configurable TTL, defaulting to 24 hours.

- **Acceptance Criteria:**
  - `specweave config get cache.ttl` shall return the current TTL in seconds.
  - `specweave config set cache.ttl 3600` shall set cache TTL to 1 hour.
  - Expired cache entries shall be cleaned up on the next relevant command invocation.
  - A `specweave cache clear` command shall clear all cached data immediately.

### PRV-09: Log Retention
Log files shall be retained for a maximum of 7 days by default, with configurable rotation.

- **Acceptance Criteria:**
  - The default log file location shall be `.specweave/logs/` with a max age of 7 days.
  - `specweave config get logs.max_age_days` shall return the configured retention period.
  - Log rotation shall be configurable via `--log-max-bytes` and `--log-backup-count`.
  - Logs shall not contain sensitive data (see SEC-02 in [security.md](security.md)).

## 5. User Controls for Graph Data Deletion

### PRV-10: Graph Reset
The user shall be able to delete the entire knowledge graph with a single command.

- **Acceptance Criteria:**
  - `specweave graph reset` shall delete the graph data store after confirmation prompt.
  - The confirmation prompt shall display the number of nodes and edges that will be deleted.
  - An optional `--force` flag shall skip the confirmation prompt.

### PRV-11: Selective Deletion
The user shall be able to delete specific nodes or subgraphs from the knowledge graph.

- **Acceptance Criteria:**
  - `specweave graph remove --node <id>` shall delete a single node and all its incident edges.
  - `specweave graph remove --source <file>` shall delete all nodes that originated from a specific markdown file.
  - `specweave graph remove --type <node-type>` shall delete all nodes of a given type.
  - All remove operations shall print a summary of what was deleted and require confirmation unless `--force` is provided.

### PRV-12: Graph Pruning
The system shall support pruning stale or low-importance nodes based on configurable heuristics.

- **Acceptance Criteria:**
  - `specweave graph prune --age <days>` shall remove nodes not accessed or modified within the specified period.
  - `specweave graph prune --orphans` shall remove nodes with no edges.
  - Pruning shall produce a report of removed nodes and require confirmation.

### PRV-13: Audit Trail of Deletions
Deleted data shall be logged with timestamps (but not the content itself) for accountability.

- **Acceptance Criteria:**
  - Every graph modification (add, update, delete) shall be logged to `.specweave/logs/graph_audit.log` with timestamp, operation type, and node/edge count.
  - The audit log shall be append-only and shall not contain the actual data values.
  - The audit log shall be rotated according to log retention policies (PRV-09).

## Cross-References

- Security requirements for secrets management are in [security.md](security.md).
- Local-first deployment model is described in [deployment.md](deployment.md).
- Data storage performance and size targets are in [performance.md](performance.md).
- Environment variable configuration for API keys is in [deployment.md](deployment.md).

## Open Questions

1. **OQ-PRV-01:** Should the system support differential privacy guarantees for telemetry if it is ever added?
2. **OQ-PRV-02:** Should the audit log be user-deletable, or should it be append-only to prevent tampering?
3. **OQ-PRV-03:** Should the graph contain a hash of each source file for integrity checking, and does this raise privacy concerns about file content exposure?

## Assumptions

- **ASM-PRV-01:** Users prefer local processing; cloud dependencies are only for enhanced features (LLM-based agents).
- **ASM-PRV-02:** The user is the sole operator of the system; no multi-tenant or shared-hosting deployment is expected.
- **ASM-PRV-03:** Logs and audit trails are for the user's own use; no compliance or regulatory requirements are imposed.

## Risks

- **RSK-PRV-01:** Users may unknowingly include sensitive data in markdown files that get ingested into the graph. Mitigation: document the data retention and deletion controls.
- **RSK-PRV-02:** If `--force` flag is used incorrectly, data may be irrecoverably deleted. Mitigation: clear confirmation prompts by default, documentation of backup strategies.
- **RSK-PRV-03:** Local-only processing may limit adoption for teams that need shared graph state. Mitigation: future optional cloud synchronization with strong privacy guarantees (end-to-end encryption).
