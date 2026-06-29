# Non-Functional Requirements

## 1. CLI Responsiveness

### NFR-01: Graph Query Latency
Knowledge graph queries shall return results within 2 seconds for graphs up to 10,000 nodes and 50,000 edges.

- **Measurement:** Time from command invocation to first output line, measured on a mid-range developer machine (4+ cores, 16GB RAM, SSD).
- **Applicable commands:** `graph query --nodes`, `graph query --neighbors`, `graph query --path`, `graph query --relations`.
- **Target:** P95 < 2000ms for simple queries (exact match lookups) and P95 < 5000ms for graph traversal queries (shortest path, k-neighbors).

### NFR-02: CLI Startup Time
The CLI shall display help text or complete parsing of a subcommand within 500ms.

- **Measurement:** Cold start time from `specweave --help` invocation to terminal output, including Python interpreter startup.
- **Target:** < 500ms cold start.

### NFR-03: Command Feedback
Every CLI command shall produce immediate feedback (status message or progress indicator) within 1 second.

- **Measurement:** Time from command invocation to first terminal output.
- **Target:** < 1000ms.

## 2. Markdown Parsing Throughput

### NFR-04: Ingest Throughput
The system shall ingest markdown files at a rate of at least 100 files per second for files averaging 10KB each.

- **Measurement:** `graph ingest --dir` with 1000 files of ~10KB each shall complete within 10 seconds (excluding LLM-dependent operations).
- **Target:** >= 100 files/sec.

### NFR-05: Incremental Ingest
Re-ingesting an already-processed directory with no changes shall complete in under 1 second (cache hit).

- **Measurement:** Running `graph ingest --dir` twice in succession on an unchanged directory.
- **Target:** < 1000ms on second run.

## 3. Graph Size Limits

### NFR-06: Target Graph Capacity
The knowledge graph shall support up to 10,000 nodes and 50,000 edges in memory without excessive resource usage.

- **Measurement:** Build a test graph with 10,000 nodes and 50,000 edges, measure memory footprint and query response times.
- **Target:** Memory < 512MB for graph data structure alone (see [performance.md](performance.md) for system-wide bounds).
- **Target:** All single-hop queries complete within the 2-second window defined in NFR-01.

### NFR-07: Graceful Degradation
When the graph exceeds configured limits, the system shall emit a warning and suggest mitigation strategies (e.g., pruning, splitting, or increasing the limit).

- **Target:** Warning at 80% of configured limit; error at 100% if hard limit is set.

## 4. Offline Capability

### NFR-08: Fully Offline Operation
All core functionality shall operate without internet connectivity.

- **Included:** Graph ingest, build, query, export, SynthScript parsing/validation/compilation, plan generation, and task decomposition.
- **Excluded:** AgentRQ agent execution that may depend on LLM APIs (see NFR-09); optional features like git push.
- **Target:** 100% of core pipeline steps shall work offline.

### NFR-09: Graceful Online-Offline Transition
When an optional online feature (e.g., LLM-based agent execution) is attempted without connectivity, the system shall produce a clear, actionable error message.

- **Target:** Error message shall identify the unreachable dependency and suggest offline alternatives.

## 5. Cross-Platform Support

### NFR-10: Supported Platforms
The system shall run on the following operating systems without code changes (beyond the standard Python packaging):

- macOS 12+ (Intel and Apple Silicon)
- Linux (kernel 5.x+, glibc 2.28+)
- Windows 10+ (via PowerShell and Command Prompt)

### NFR-11: Filesystem Compatibility
All file paths and commands shall be compatible with case-sensitive and case-insensitive filesystems, and with Windows path separators.

- **Target:** No hardcoded POSIX-only paths; use `pathlib` throughout.

### NFR-12: Terminal Compatibility
CLI output shall render correctly in common terminals: macOS Terminal, iTerm2, Linux xterm/gnome-terminal, Windows Terminal, and Windows Command Prompt.

- **Target:** Unicode output where supported; ASCII fallback for narrow or legacy terminals. Detect via `sys.stdout.encoding`.

## 6. Python Version

### NFR-13: Supported Python Versions
The system shall support Python 3.11 and later (3.11, 3.12, 3.13+).

- **Measurement:** CI matrix shall run all tests on Python 3.11, 3.12, and the latest 3.x release.
- **Target:** Zero test failures across all supported versions.

### NFR-14: Dependency Constraints
All Python dependencies shall be available for Python 3.11+ on all three supported platforms via PyPI, with pinned versions for reproducibility.

## Cross-References

- Performance targets for graph operations are detailed in [performance.md](performance.md).
- Security requirements for local-only data handling are in [security.md](security.md).
- Privacy requirements for telemetry and local processing are in [privacy.md](privacy.md).
- Memory usage bounds and storage requirements are specified in [performance.md](performance.md).

## Open Questions

1. **OQ-NFR-01:** Should the system support a daemon/server mode with hot-reload, or remain purely CLI-driven?
2. **OQ-NFR-02:** What is the minimum acceptable RAM for production use? 512MB target is optimistic for large graphs.
3. **OQ-NFR-03:** Should there be a JSON-RPC or gRPC API in addition to CLI, or is CLI the only interface?

## Assumptions

- **ASM-NFR-01:** Users will typically have SSDs; HDD performance is not optimized for.
- **ASM-NFR-02:** The target developer machine has at least 4 CPU cores and 16GB RAM.
- **ASM-NFR-03:** Graph files are stored locally; network filesystems (NFS, SMB) are not tested or optimized for.
- **ASM-NFR-04:** Python 3.11 is widely available on all target platforms by the time of release.

## Risks

- **RSK-NFR-01:** Python's GIL limits parallelism for CPU-bound graph operations; may need multiprocessing or a C extension for target throughput.
- **RSK-NFR-02:** Windows terminal emulation (especially legacy Command Prompt) may have Unicode display issues requiring fallback logic.
- **RSK-NFR-03:** Cold startup time of 500ms may be difficult to achieve with heavy import chains common in Python CLI tools.
