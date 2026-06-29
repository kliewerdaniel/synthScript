# Roadmap

Detailed planning documents are in [docs/planning/](planning/):

- [phase_1.md](planning/phase_1.md) -- Phase 1 plan
- [phase_2.md](planning/phase_2.md) -- Phase 2 plan
- [phase_3.md](planning/phase_3.md) -- Phase 3 plan
- [phase_4.md](planning/phase_4.md) -- Phase 4 plan
- [mvp.md](planning/mvp.md) -- MVP implementation plan
- [future_features.md](planning/future_features.md) -- Future feature descriptions
- [technical_debt.md](planning/technical_debt.md) -- Technical debt tracking
- [risks.md](planning/risks.md) -- Risk register

## Milestone 1: Documentation Complete

Generate the full documentation tree. No application code.

**Deliverables:**
- [README.md](README.md) -- Project overview
- [vision.md](vision.md) -- Project vision
- [architecture.md](architecture.md) -- High-level architecture
- [roadmap.md](roadmap.md) -- This document
- [requirements.md](requirements.md) -- Requirements summary
- [constraints.md](constraints.md) -- Design constraints
- [goals.md](goals.md) -- Project goals
- [non_goals.md](non_goals.md) -- Explicit non-goals
- [system_context.md](system_context.md) -- System context

**Sub-directories:** [architecture/](architecture/), [planning/](planning/), [requirements/](requirements/), [specifications/](specifications/), [agents/](agents/), [personas/](personas/)

**Acceptance Criteria:**
- Every document is internally cross-referenced
- Documentation is the canonical source of truth
- No application code exists
- All planning documents identify open questions, assumptions, risks, and acceptance criteria

See [spec.md](../spec.md) for the milestone specification.

## Milestone 2: MVP CLI

The first executable version. A CLI that supports the full cycle from repository ingestion to agent task execution.

**Features:**
- Markdown repository ingestion (read existing Git repo)
- Knowledge graph generation from docs and source code
- SynthScript compilation from graph data
- SpecWeave planning generation (requirements, tasks, milestones)
- AgentRQ task creation via MCP
- Human approval checkpoints
- Git commits for completed artifacts
- Documentation regeneration from updated graph

**Acceptance Criteria:**
- CLI can read an existing Git repository
- CLI builds a knowledge graph from documentation and source code
- CLI generates a complete implementation specification using SpecWeave
- CLI decomposes the specification into executable tasks
- CLI submits tasks to AgentRQ-managed agents
- CLI tracks execution, approvals, and completion
- CLI regenerates documentation after implementation
- CLI feeds updated artifacts back into the knowledge graph

See [docs/planning/mvp.md](planning/mvp.md) for the detailed MVP plan.

## Milestone 3+: Advanced Features

Beyond the MVP, the roadmap includes:

- **Persona system** -- Define and register agent personas with specific capabilities, tools, and review criteria
- **Plugin system** -- Extension points for LLM providers, graph databases, vector stores, embeddings, documentation generators, testing frameworks, and deployment targets
- **Self-verification** -- SpecWeave gates that validate specifications against the knowledge graph
- **Speculative reasoning** -- Draft-and-verify architecture alternatives before committing
- **Multi-repository support** -- Knowledge graph spanning multiple Git repositories
- **Advanced analytics** -- Execution metrics, drift detection, trend analysis

See [docs/planning/future_features.md](planning/future_features.md) for the full list.

## Current Status

**Milestone 1 is in progress.** All deliverables in M1 are documentation files. No application code has been written. See [docs/planning/phase_1.md](planning/phase_1.md) for current phase details.
