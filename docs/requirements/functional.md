# Functional Requirements

## 1. Knowledge Graph Subsystem

### 1.1 Ingest Markdown Documents
The system shall ingest markdown files from a specified directory (recursively) and extract entities, relations, and attributes into the knowledge graph.

- **Acceptance Criteria:**
  - Given a directory with `.md` files, running `specweave graph ingest --dir ./docs` shall process all markdown files recursively.
  - Each file's front matter, headings, and content sections shall be parsed into nodes with appropriate types.
  - Links between files (e.g., `[link](other.md)`) shall be extracted as relations.
  - Duplicate nodes shall be merged or deduplicated based on configurable identity rules.
  - Non-markdown files shall be ignored with a warning logged.
  - The command shall report the number of nodes and relations added.

### 1.2 Build Graph
The system shall construct an in-memory directed graph from ingested data, persisted to disk for interrupt-resume.

- **Acceptance Criteria:**
  - A `specweave graph build` command shall construct the graph from previously ingested files.
  - The graph shall support typed nodes (Document, Section, Concept, Entity, Claim) and typed edges (references, defines, extends, contradicts).
  - Graph state shall be serialized to a configurable storage path (default: `.specweave/graph.json` or equivalent).
  - Incremental ingest shall update the graph without a full rebuild.

### 1.3 Query Graph
The system shall support queries against the knowledge graph via CLI.

- **Acceptance Criteria:**
  - `specweave graph query --nodes <pattern>` shall return matching nodes with their properties and adjacent edges.
  - `specweave graph query --relations <type>` shall return edges of the specified type.
  - `specweave graph query --path <source> <target>` shall return shortest paths between two nodes.
  - `specweave graph query --neighbors <node-id>` shall return directly connected nodes.
  - Results shall be displayed in the terminal as formatted tables or YAML/JSON output with `--output json` or `--output yaml`.
  - Results shall be filterable by node type and relation type.

### 1.4 Export Graph
The system shall export the knowledge graph to standard formats.

- **Acceptance Criteria:**
  - `specweave graph export --format graphml` shall produce a GraphML file.
  - `specweave graph export --format json` shall produce a JSON adjacency list.
  - `specweave graph export --format csv` shall produce separate nodes.csv and edges.csv files.
  - The user shall specify an output path via `--output`.

## 2. SynthScript Subsystem

### 2.1 Parse Specifications
SynthScript specifications shall be parsed from `.sspec` files into an intermediate representation.

- **Acceptance Criteria:**
  - `specweave synth parse --file spec.sspec` shall parse the file and output a validated AST as JSON.
  - The parser shall recognize SynthScript syntax: declarations, constraints, relations, types, and annotations.
  - Parse errors shall report file, line, column, and a human-readable message.
  - Multiple `.sspec` files in a directory shall be parseable in a single command via `--dir`.

### 2.2 Compile to Plans
The system shall compile parsed SynthScript specifications into structured planning documents.

- **Acceptance Criteria:**
  - `specweave synth compile --dir ./specs` shall produce one or more planning documents from `.sspec` files.
  - The compiler shall resolve cross-file references and report unresolved symbols.
  - Output shall be valid YAML or JSON conforming to the planning document schema.
  - Compilation shall fail with a non-zero exit code and error messages on validation failure.

### 2.3 Validate Specifications
The system shall validate SynthScript specifications for correctness and completeness.

- **Acceptance Criteria:**
  - `specweave synth validate --dir ./specs` shall check all `.sspec` files without producing output plans.
  - Validation shall detect: type errors, missing required fields, dangling references, circular dependencies, and constraint violations.
  - Validation results shall include severity levels (error, warning, info).
  - A non-zero exit code shall indicate validation errors.

## 3. SpecWeave Subsystem

### 3.1 Generate Planning Documents
The SpecWeave compiler shall transform the compiled SynthScript IR into human-readable planning documents.

- **Acceptance Criteria:**
  - `specweave plan generate --spec <path>` shall produce planning documents in Markdown format.
  - Planning documents shall include: objectives, scope, dependencies, task decomposition, and acceptance criteria.
  - Documents shall be written to a configurable output directory (default: `.specweave/plans/`).
  - Generated documents shall reference source `.sspec` file locations.

### 3.2 Decompose Plans
The system shall decompose high-level plans into discrete, actionable tasks.

- **Acceptance Criteria:**
  - `specweave plan decompose --plan <path>` shall split a planning document into a task list.
  - Each task shall have: a unique ID, description, dependencies, estimated complexity, and assigned agent type.
  - Tasks shall be ordered according to dependency resolution (topological sort).
  - Decomposition shall be configurable via `--granularity` (coarse, medium, fine).

## 4. AgentRQ Subsystem

### 4.1 Create Tasks
The system shall create AgentRQ tasks from decomposed plans.

- **Acceptance Criteria:**
  - `specweave agent create --plan <path>` shall create tasks in the AgentRQ task queue.
  - Each task shall include all metadata from decomposition plus status (pending), creation timestamp, and priority.
  - Task creation shall be idempotent (running twice on the same plan shall not duplicate tasks).
  - The command shall output the list of created task IDs.

### 4.2 Assign Agents
The system shall assign coding agents to tasks based on task requirements and agent capabilities.

- **Acceptance Criteria:**
  - `specweave agent assign --task <id>` shall assign an available agent to the specified task.
  - Agent assignment shall consider: task type, agent specialization, load, and priority.
  - The assignment strategy shall be configurable (round-robin, capability-match, load-balanced).
  - Unassigned tasks after assignment shall remain in pending state with a warning.

### 4.3 Track Status
The system shall track the status of all tasks and agents through the execution lifecycle.

- **Acceptance Criteria:**
  - `specweave agent status` shall display a summary table of all tasks and their statuses.
  - Task statuses shall include: pending, assigned, in_progress, awaiting_approval, completed, failed, blocked.
  - `specweave agent status --task <id>` shall show detailed information for a single task.
  - Status updates from agents shall be reflected within 5 seconds.
  - `specweave agent status --watch` shall provide a live-updating view.

### 4.4 Human Approval
The system shall support optional human-in-the-loop approval for task execution.

- **Acceptance Criteria:**
  - Tasks with status `awaiting_approval` shall block further execution until approved or rejected.
  - `specweave agent approve --task <id>` shall advance the task to in_progress.
  - `specweave agent reject --task <id>` shall return the task to pending with rejection reason recorded.
  - Approval requirements shall be configurable per task type or globally.
  - The system shall notify via configurable channels (CLI output, webhook) when approval is needed.

## 5. Artifacts Subsystem

### 5.1 Generate Documentation
The system shall produce documentation artifacts from completed tasks.

- **Acceptance Criteria:**
  - `specweave artifact doc --task <id> --output <path>` shall generate documentation from task results.
  - Documentation format shall be Markdown by default, configurable to HTML.
  - Generated docs shall include: task summary, implementation details, usage examples, and references to source code.
  - Documentation shall be structured according to a configurable template.

### 5.2 Update Knowledge Graph
The system shall update the knowledge graph with artifacts and implementation metadata.

- **Acceptance Criteria:**
  - After task completion, `specweave artifact update-graph --task <id>` shall add new nodes and relations from generated artifacts.
  - Each artifact shall become a node linked to the implementing task, the relevant spec, and the code modules.
  - The graph update shall be incremental (only new/changed data), not a full rebuild.
  - A summary of graph changes shall be printed.

### 5.3 Git Commit
The system shall optionally commit generated artifacts to the project repository.

- **Acceptance Criteria:**
  - `specweave artifact commit --task <id> --message "feat: implement parser"` shall stage and commit artifacts.
  - The commit message shall default to a structured format based on task metadata.
  - The command shall not push automatically; the user must push manually.
  - If the working directory has uncommitted changes unrelated to the task, the system shall warn but proceed.

## Cross-References

- Knowledge Graph data feeds into SynthScript compilation (Section 2.2) and is updated by Artifacts (Section 5.2).
- SynthScript compiled plans are consumed by SpecWeave planning (Section 3.1).
- SpecWeave decomposed plans are consumed by AgentRQ task creation (Section 4.1).
- AgentRQ completed tasks produce artifacts (Section 5.1) that update the knowledge graph (Section 5.2).
- Non-functional constraints (CLI responsiveness, graph size) are defined in [nonfunctional.md](nonfunctional.md).
- Performance targets for each subsystem are defined in [performance.md](performance.md).

## Open Questions

1. **OQ-FUNC-01:** Should graph ingest support streaming input from stdin in addition to directory scanning?
2. **OQ-FUNC-02:** Should the human approval flow support a `--batch-approve` flag for approving all awaiting tasks?
3. **OQ-FUNC-03:** Should git commit optionally create a PR via `gh` CLI integration?
4. **OQ-FUNC-04:** What is the canonical SynthScript syntax? Is it TOML-like, YAML-like, or a custom DSL?
5. **OQ-FUNC-05:** Should the system support task retry with backoff after failure?

## Assumptions

- **ASM-FUNC-01:** The user has write permissions to the target output directories.
- **ASM-FUNC-02:** Git is installed and configured if the commit feature is used.
- **ASM-FUNC-03:** The knowledge graph fits in memory for typical project sizes (see [performance.md](performance.md) for limits).
- **ASM-FUNC-04:** AgentRQ agents are external processes or services; the system communicates via stdin/stdout or HTTP.
- **ASM-FUNC-05:** SynthScript `.sspec` files adhere to a single, stable syntax specification.

## Risks

- **RSK-FUNC-01:** Large monorepos may exceed default graph size limits, requiring streaming or page-to-disk strategies (see [performance.md](performance.md)).
- **RSK-FUNC-02:** AgentRQ integration relies on external agent implementations; agent failure or misbehavior could stall the pipeline.
- **RSK-FUNC-03:** Markdown parsing is inherently ambiguous; edge cases in non-standard markdown may produce incorrect graphs.
- **RSK-FUNC-04:** Circular dependency detection in SynthScript validation may have false positives or miss indirect cycles.
