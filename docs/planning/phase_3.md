# Phase 3: Agent Integration

**Status:** Not started
**Dependencies:** [Phase 2: Core Infrastructure](../planning/phase_2.md)
**Produces:** Task generation from execution graph, AgentRQ pipeline execution, human approval workflow, git commit automation
**Estimated effort:** 14-21 days

## Overview

Phase 3 connects the infrastructure built in Phase 2 to AgentRQ, enabling end-to-end execution from a Git repository through knowledge graph construction, planning, task decomposition, agent execution, human approval, and automated git commits.

## Deliverables

| Component | Description | Links |
|---|---|---|
| Execution Graph to Tasks | Decomposes planning output into discrete, assignable AgentRQ tasks | [Task Model](../specifications/task_model.md), [Execution Graph](../architecture/execution_graph.md) |
| AgentRQ Client | Wraps AgentRQ API for workspace management, queue operations, task submission, and status polling | [Agent Pipeline](../architecture/agent_pipeline.md), [AgentRQ Integration](../specifications/task_model.md) |
| Agent Pipeline Orchestrator | Coordinates task assignment, execution, retry, and completion across AgentRQ agents | [Execution Model](../specifications/execution_model.md) |
| Human Approval Workflow | Pauses pipeline after code generation, presents diff, waits for approval or rejection before commit | [Approval Model](../specifications/approval_model.md) |
| Git Commit Automation | Stages changes, creates commits with structured messages, optionally pushes to remote | [Workspace Model](../specifications/workspace_model.md) |
| Notification System | Notifies on task completion, approval needed, failures (initially console output, stubs for future channels) | [Future Features](../planning/future_features.md#ui-and-collaboration) |

## Acceptance Criteria

1. `specweave-cli run` executes the full pipeline: ingest, graph, compile, plan, task, execute, review, commit.
2. Pipeline generates AgentRQ tasks from the execution graph, each with a title, description, and acceptance criteria.
3. Tasks are submitted to AgentRQ and picked up by registered agents.
4. Agent execution produces code artifacts in the repository workspace.
5. Pipeline pauses at the approval gate and presents a diff for human review.
6. On approval, changes are committed with a structured message referencing the knowledge graph.
7. On rejection, pipeline logs the reason and exits gracefully without committing.
8. End-to-end execution on a small test repository produces a valid commit.
9. All errors (network, agent failure, invalid approval) produce actionable error messages.

## Open Questions

- Should AgentRQ run as a sidecar process, a subprocess, or communicate via REST API?
- How is agent output validated before presenting for human approval -- linting, compilation, tests?
- What happens if approval is pending for more than N hours -- timeout, notify, or block indefinitely?
- Should the approval workflow support partial approval (some tasks approved, others rejected)?
- How should the pipeline recover from a failed AgentRQ task -- retry, skip, abort?
- What git context is included in the commit message -- graph node IDs, task IDs, or free text summaries?
- Should the pipeline check for unpushed commits and dirty working trees before starting?

## Assumptions

- AgentRQ is operational and accessible via its documented API.
- AgentRQ agent definitions (`docs/agents/`) map 1:1 to registered AgentRQ agents.
- Human approval is interactive (CLI prompt). Non-interactive (CI) mode is deferred to [Future Features](../planning/future_features.md#cicd-integration).
- Git operations are local; remote push is optional and configurable.
- Each pipeline run produces at most one commit.
- AgentRQ handles task queueing, concurrency, and agent lifecycle internally.
- The approval workflow is synchronous -- the CLI blocks until a decision is made.

## Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| AgentRQ API changes or breaking upgrades | Medium | High | Abstract AgentRQ client behind an interface; write integration tests |
| Agent execution produces low-quality code | Medium | High | Add automated quality gates (lint, test) before the approval gate |
| Human approval becomes a bottleneck | Medium | Medium | Support batch approval and configurable timeout in a future iteration |
| Git merge conflicts on generated artifacts | Low | High | Ensure generated artifacts are isolated; document conflict resolution strategy |
| Pipeline run duration exceeds expectations | Medium | Medium | Add progress indicators; support recovery from checkpoints |
| AgentRQ agent misconfiguration leads to silent failures | Medium | High | Add agent health check at pipeline start |

## Dependencies on Other Documents

- [Task Model](../specifications/task_model.md) -- defines task structure and lifecycle
- [Approval Model](../specifications/approval_model.md) -- approval gate schema and behavior
- [Workspace Model](../specifications/workspace_model.md) -- workspace layout for generated artifacts
- [Agent Pipeline](../architecture/agent_pipeline.md) -- orchestration flow
- [Agents](../agents/architect.md) -- agent definitions and capabilities

## Definition of Done

- Full pipeline executes end-to-end on a test repository.
- Human approval gate accepts and rejects as expected.
- Git commits are created with correct content and messages.
- Integration test covers the entire pipeline.
- Error paths (agent failure, approval rejection, network error) are exercised.
- Phase 3 is marked complete; Phase 4 begins.
