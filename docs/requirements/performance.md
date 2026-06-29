# Performance Requirements

## 1. Graph Build Time

### PRF-01: Full Build, Small Repository
Building the knowledge graph from 100 markdown files (avg. 10KB) shall complete within 5 seconds.

- **Measurement:** Time from `graph build` invocation to completion, excluding LLM-dependent operations.
- **Target:** < 5s for 100 files.

### PRF-02: Full Build, Medium Repository
Building the knowledge graph from 500 markdown files (avg. 10KB) shall complete within 30 seconds.

- **Measurement:** Same as PRF-01, with 500 files.
- **Target:** < 30s for 500 files.

### PRF-03: Full Build, Large Repository
Building the knowledge graph from 1000 markdown files (avg. 10KB) shall complete within 120 seconds.

- **Measurement:** Same as PRF-01, with 1000 files.
- **Target:** < 120s for 1000 files.

### PRF-04: Incremental Build
Re-building after a single file change (1 file modified out of 100) shall complete within 2 seconds.

- **Measurement:** Time from `graph build` (incremental) invocation to completion.
- **Target:** < 2s for 1 changed file in a 100-file project.

### PRF-05: Scalability Model
Graph build time shall scale no worse than O(n log n) with respect to the number of files, where n is the count of markdown files.

- **Measurement:** Benchmark at 10, 50, 100, 500, and 1000 files; fit a curve.
- **Target:** R-squared >= 0.95 for O(n log n) or better.

## 2. SynthScript Compilation Latency

### PRF-06: Parse Small Spec
Parsing a single SynthScript file of 100 lines shall complete within 500ms.

- **Measurement:** `synth parse --file spec.sspec` cold start to completion.
- **Target:** < 500ms.

### PRF-07: Parse Project Spec
Parsing a project with 50 SynthScript files (total ~5000 lines) shall complete within 5 seconds.

- **Measurement:** `synth parse --dir ./specs` to completion.
- **Target:** < 5s.

### PRF-08: Compile to Plan
Compiling parsed SynthScript IR into planning documents for a 50-file project shall complete within 10 seconds.

- **Measurement:** `synth compile --dir ./specs` to completion.
- **Target:** < 10s.

### PRF-09: Validate
Validating 50 SynthScript files shall complete within 3 seconds.

- **Measurement:** `synth validate --dir ./specs` to completion.
- **Target:** < 3s.

## 3. Concurrent Task Execution

### PRF-10: Default Concurrency
The system shall support executing up to 4 AgentRQ tasks concurrently by default.

- **Measurement:** Run 4 independent tasks; measure wall-clock time vs. sequential execution. The concurrent run should be significantly faster.
- **Target:** At least 2x speedup over sequential for 4 independent tasks.

### PRF-11: Maximum Concurrency
The system shall support at least 8 concurrent tasks when configured via `--max-concurrency`.

- **Measurement:** Same as PRF-10, with 8 tasks and `--max-concurrency 8`.
- **Target:** Tasks complete without resource starvation or errors.

### PRF-12: Concurrency Overhead
The overhead of concurrent execution management shall not exceed 5% of total execution time.

- **Measurement:** Compare wall-clock time with overhead instrumented vs. estimated ideal parallel speedup.
- **Target:** Overhead < 5%.

## 4. Memory Usage Bounds

### PRF-13: System Memory Target
The entire application shall operate within 512MB of RAM for the target workload (10K nodes, 50K edges, 1000-file project).

- **Measurement:** `memory_profiler` or similar during full pipeline execution on target workload.
- **Target:** Peak RSS < 512MB.

### PRF-14: Graph Memory Budget
The in-memory graph data structure shall not exceed 256MB for 10,000 nodes and 50,000 edges.

- **Measurement:** Instantiate graph with 10K nodes and 50K edges; measure `sys.getsizeof` recursively or RSS delta.
- **Target:** < 256MB.

### PRF-15: Parser Memory
SynthScript parser and compiler shall not exceed 128MB of additional memory during compilation of a 50-file project.

- **Measurement:** Compile 50 files; measure peak memory delta from baseline.
- **Target:** < 128MB.

### PRF-16: Graceful OOM
If the system approaches the memory limit, it shall emit a warning at 80% usage and shall not crash with an unhandled MemoryError.

- **Measurement:** Artificially increase graph size past limit; verify warning and graceful exit.
- **Target:** Clean exit with actionable error message.

## 5. Storage for Knowledge Graph State

### PRF-17: Graph Serialization Size
The serialized knowledge graph for 10,000 nodes and 50,000 edges shall not exceed 50MB on disk (JSON format).

- **Measurement:** Export graph to JSON; check file size.
- **Target:** < 50MB.

### PRF-18: Graph Persistence Write Time
Serializing the graph to disk shall complete within 5 seconds for the target workload.

- **Measurement:** Time to write full graph to `.specweave/graph.json` or equivalent.
- **Target:** < 5s.

### PRF-19: Graph Persistence Read Time
Deserializing the graph from disk shall complete within 5 seconds for the target workload.

- **Measurement:** Cold start, time to load graph from disk into memory.
- **Target:** < 5s.

### PRF-20: Incremental Persistence
Writing incremental changes to the graph (delta) shall complete within 1 second.

- **Measurement:** Add 10 nodes and 20 edges to an existing graph; measure write time.
- **Target:** < 1s.

## Cross-References

- Non-functional responsiveness requirements are defined in [nonfunctional.md](nonfunctional.md).
- Graph size limits and capacity targets are in [nonfunctional.md](nonfunctional.md).
- Storage constraints and data retention policies are in [privacy.md](privacy.md).
- Memory bounds are relevant to deployment configuration in [deployment.md](deployment.md).

## Open Questions

1. **OQ-PRF-01:** Should the graph backend use an embedded database (SQLite, DuckDB) instead of in-memory JSON for larger-than-memory workloads?
2. **OQ-PRF-02:** Can SynthScript compilation be parallelized across files, or is it inherently sequential due to cross-references?
3. **OQ-PRF-03:** Are the 512MB memory targets realistic for the full pipeline including LLM-based agent execution?

## Assumptions

- **ASM-PRF-01:** AgentRQ tasks are I/O-bound (network calls to agents), enabling higher concurrency than CPU-bound tasks.
- **ASM-PRF-02:** The 1000-file limit for repositories is the 95th percentile target; larger repos may need the database backend from OQ-PRF-01.
- **ASM-PRF-03:** JSON serialization is the baseline; binary formats (MessagePack, BSON) are optional optimizations.

## Risks

- **RSK-PRF-01:** Python's memory overhead for object-oriented graph representations may exceed the 256MB budget; may require `__slots__`, `array`, or NumPy-backed structures.
- **RSK-PRF-02:** JSON serialization of large graphs may block the event loop; streaming JSON writers may be required.
- **RSK-PRF-03:** Incremental build detection requires reliable file modification tracking; `mtime` is unreliable on some filesystems (e.g., network mounts, git checkout resets).
