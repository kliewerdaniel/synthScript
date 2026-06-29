# Security Requirements

## 1. Secrets Management

### SEC-01: No Secrets in Knowledge Graph
The knowledge graph shall never store API keys, tokens, passwords, or other secrets.

- **Acceptance Criteria:**
  - A dedicated security scan (`specweave audit secrets`) shall detect any secrets in the graph and report their locations.
  - The graph data model shall have no fields intended for secrets.
  - If a markdown file containing secrets is ingested, the system shall not propagate those secrets into graph node properties unless explicitly configured with a `--allow-secrets` flag (which defaults to off).

### SEC-02: API Key Management
API keys for LLM providers and external services shall be read exclusively from environment variables, never from configuration files or the knowledge graph.

- **Acceptance Criteria:**
  - Environment variables shall follow the pattern `SPECWEAVE_<PROVIDER>_API_KEY` (e.g., `SPECWEAVE_OPENAI_API_KEY`).
  - A `specweave config env` command shall print required environment variable names (but not their values).
  - The system shall refuse to start if required API keys are missing, with a clear error message indicating which variables are unset.
  - No API key shall appear in logs, error messages (except masked: `***...key`), or output files.

### SEC-03: Configuration File Security
Configuration files (YAML/JSON) shall support referencing environment variables for sensitive values.

- **Acceptance Criteria:**
  - Config files shall support an `env:` prefix syntax (e.g., `api_key: ${SPECWEAVE_OPENAI_API_KEY}`) that is resolved at runtime.
  - A `specweave config validate` command shall check for unresolved environment variable references.
  - Config files with hardcoded secrets shall trigger a warning on `specweave config validate`.

## 2. Local Storage

### SEC-04: Local-Only Storage by Default
All persistent state (knowledge graph, plans, task queues) shall be stored locally by default, with no automatic synchronization to remote services.

- **Acceptance Criteria:**
  - Default storage paths shall be relative to the project directory (`.specweave/`).
  - No data shall be sent to external services unless explicitly configured by the user.
  - Any remote storage configuration shall require an explicit flag or config key (e.g., `sync.remote_url`).

### SEC-05: Configurable Data Directory
The user shall be able to specify an alternative data directory via `--data-dir` or the `SPECWEAVE_DATA_DIR` environment variable.

- **Acceptance Criteria:**
  - All writes shall go to the specified data directory.
  - The data directory shall be created with restrictive permissions (see SEC-06) if it does not exist.

## 3. File Permissions

### SEC-06: Restrictive Default Permissions
The `specweave init` command and all data directory creation shall set permissions to `0700` (owner-only read/write/execute) on Unix systems.

- **Acceptance Criteria:**
  - `specweave init` produces a `.specweave/` directory with mode `0700` (or platform-equivalent restrictive permissions on Windows).
  - Configuration files containing resolved secrets in memory are never written to disk with permissions more permissive than `0600`.
  - A `specweave audit permissions` command shall check and report the permissions of all SpecWeave-managed files and directories.

### SEC-07: umask Awareness
The system shall respect the user's umask but shall never create files or directories with permissions more permissive than `0644` for files and `0755` for directories.

## 4. Command Execution

### SEC-08: No Arbitrary Shell Commands
The system shall not execute arbitrary shell commands from user input, configuration files, or knowledge graph data.

- **Acceptance Criteria:**
  - All agent commands shall be predefined and parameterized through a strict allowlist.
  - Configuration files shall not support inline shell execution or command substitution.
  - Git operations shall use the GitPython library (or equivalent) rather than constructing shell command strings.
  - A security audit (`specweave audit commands`) shall report all registered command handlers.

### SEC-09: Subprocess Isolation
If subprocess execution is required (e.g., invoking external agents), the subprocess shall run with minimal privileges and a restricted environment.

- **Acceptance Criteria:**
  - Subprocesses shall not inherit the parent's full environment unless explicitly required.
  - Subprocess execution shall use `subprocess.run` with `shell=False` exclusively.
  - Paths passed to subprocesses shall be validated against directory traversal patterns (`../`, `..\\`, absolute paths).

### SEC-10: Path Traversal Prevention
All file operations shall be validated against path traversal attacks.

- **Acceptance Criteria:**
  - User-supplied paths in CLI arguments and configuration files shall be resolved through `pathlib.Path.resolve()` and checked against the project root.
  - A path that escapes the project or data directory shall be rejected with an error.

## 5. Dependency Security

### SEC-11: Dependency Pinning
All Python dependencies shall be pinned to exact versions in the distribution manifest.

- **Acceptance Criteria:**
  - `pyproject.toml` or `requirements.txt` shall specify exact versions.
  - A `specweave audit dependencies` command shall check pinned versions against known vulnerability databases (optional, requires network).
  - CI shall include Dependabot or Renovate for automated dependency updates.

## Cross-References

- Privacy requirements for data handling are in [privacy.md](privacy.md).
- Environment variable configuration patterns are described in [deployment.md](deployment.md).
- API key usage for LLM providers relates to AgentRQ in [functional.md](functional.md) Section 4.

## Open Questions

1. **OQ-SEC-01:** Should AgentRQ tasks execute in a sandboxed environment (Docker, gVisor, Firecracker)? If so, what is the minimum sandbox?
2. **OQ-SEC-02:** Should the system support signing or checksum verification of configuration files?
3. **OQ-SEC-03:** What is the threat model for multi-tenant usage? Currently assumed single-user.
4. **OQ-SEC-04:** Should knowledge graph data be encrypted at rest (e.g., via SQLite encryption extension)?

## Assumptions

- **ASM-SEC-01:** The system is used by a single developer on a personal workstation; multi-tenant or server deployments are out of scope.
- **ASM-SEC-02:** API keys in environment variables are considered sufficiently secure for the target use case.
- **ASM-SEC-03:** External agents (AgentRQ) are trusted processes; the threat model does not include malicious agents.
- **ASM-SEC-04:** The project directory is assumed to have standard filesystem security (no shared hosting environments).

## Risks

- **RSK-SEC-01:** A compromised environment (e.g., malware reading env vars) could expose API keys. This is accepted as outside the system's control.
- **RSK-SEC-02:** Dependency pinning may lead to outdated libraries with known CVEs; regular updates are required.
- **RSK-SEC-03:** If AgentRQ communicates over HTTP (not HTTPS), credentials or task data could be intercepted on the local network.
- **RSK-SEC-04:** Path traversal validation may have platform-specific edge cases (e.g., symlinks, junctions on Windows) that bypass checks.
