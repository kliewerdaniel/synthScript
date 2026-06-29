# Risks

**Status:** Living document
**Last updated:** Phase 1 baseline

This document catalogs risks to the SpecWeave AgentRQ project. Risks are assessed for likelihood and impact, with planned mitigations. This document should be reviewed at the start of each [phase](../planning/phase_1.md).

## Risk Matrix

| Risk | Likelihood | Impact | Risk Score | Phase Detected |
|---|---|---|---|---|
| LLM quality variance | High | High | Critical | All |
| Graph complexity explosion | Medium | High | High | [Phase 2](../planning/phase_2.md) |
| AgentRQ API changes | Medium | High | High | [Phase 3](../planning/phase_3.md) |
| User adoption friction | High | Medium | High | All |
| Scope creep | High | Medium | High | All |
| Knowledge graph staleness | Medium | High | High | [Phase 4](../planning/phase_4.md) |
| Offline Ollama limitations | Medium | Medium | Medium | All |
| Pipeline performance | Medium | Medium | Medium | [Phase 3](../planning/phase_3.md) |
| Single developer bus factor | High | High | High | All |

## Detailed Risk Descriptions

### LLM Quality Variance

**Description:** The LLM agents (Architect, Planner, Developer, Reviewer) produce inconsistent or low-quality output. Different models, temperature settings, or prompt styles cause wide variance in plan quality, code correctness, and documentation coherence.

**Affected phases:** All (agents used in [Phase 3](../planning/phase_3.md) and [Phase 4](../planning/phase_4.md))

**Impact:** Unusable agent output erodes trust in the pipeline. Users must manually fix or re-generate content.

**Mitigation:**
- Add automated quality gates -- compile check, lint, test execution -- before the human approval gate in [Phase 3](../planning/phase_3.md).
- Support configurable LLM providers and prompt templates so users can experiment.
- Log all agent outputs for audit and improvement.
- Implement strict output schema validation (parse agent output as structured data, not free text).
- Define agent prompts in [docs/agents/](../agents/architect.md) as reviewed specifications.

**Trigger:** Any three consecutive pipeline runs produce agent output that requires manual rewrites before approval.

### Graph Complexity Explosion

**Description:** As the knowledge graph grows, node and edge counts increase nonlinearly. Traversal, serialization, and merge operations become slow or unmanageable.

**Affected phases:** [Phase 2](../planning/phase_2.md), [Phase 4](../planning/phase_4.md)

**Impact:** Pipeline runtime becomes impractical for real-world repositories. Graph operations time out.

**Mitigation:**
- Define clear bounds on node types and edge types in [Graph Nodes](../specifications/graph_nodes.md) and [Graph Edges](../specifications/graph_edges.md).
- Implement subgraph extraction -- only the relevant portion of the graph for the current task is processed.
- Profile graph operations on large inputs during Phase 2.
- Design the graph abstraction (in [Technical Debt](../planning/technical_debt.md#in-memory-graph-vs-persistent-storage)) to support swapping to a performant backend.

**Trigger:** Graph construction or traversal exceeds 10 seconds on a 1000-node graph.

### AgentRQ API Changes

**Description:** AgentRQ is an external system. API changes, version upgrades, or service interruptions break the pipeline.

**Affected phases:** [Phase 3](../planning/phase_3.md), ongoing

**Impact:** Pipeline cannot create or execute tasks. Blocked until integration is updated.

**Mitigation:**
- Abstract AgentRQ behind a task execution interface (as noted in [Technical Debt](../planning/technical_debt.md#agentrq-client-coupling)).
- Write integration tests that catch API breakage early.
- Pin AgentRQ client version in the project configuration.
- Monitor AgentRQ changelog and deprecation notices.

**Trigger:** Any integration test failure caused by an AgentRQ API change.

### User Adoption Friction

**Description:** The CLI-first, local-first design may deter users accustomed to web UIs or managed services. Configuration complexity, dependency management, and lack of visual feedback slow adoption.

**Affected phases:** Post-MVP, ongoing

**Impact:** Low adoption even if the pipeline is functionally complete. The project does not gain a community or contributors.

**Mitigation:**
- Provide a "quick start" guide that sets up the pipeline in under 5 commands.
- Add `init` and `demo` subcommands that scaffold a test project and run the pipeline.
- Collect early user feedback and prioritize the highest-value UX improvements.
- Document the rationale for CLI-first in [docs/architecture/overview.md](../architecture/overview.md).

**Trigger:** Fewer than 10 GitHub stars or 3 external users within 3 months of MVP announcement.

### Scope Creep

**Description:** Features from [Future Features](../planning/future_features.md) or user requests are pulled into MVP development, extending timelines and increasing complexity.

**Affected phases:** All

**Impact:** MVP is delayed or never completed. The codebase accumulates half-finished features.

**Mitigation:**
- Maintain a strict MVP boundary in [mvp.md](../planning/mvp.md). Any new feature must be explicitly listed or rejected.
- Review feature requests against the MVP acceptance criteria. If it is not required for a successful end-to-end pipeline run, defer it.
- At the start of each phase, reaffirm the scope. Document scope changes and their timeline impact.

**Trigger:** Any feature outside the MVP list is proposed for implementation during Phase 2, 3, or 4.

### Knowledge Graph Staleness

**Description:** The knowledge graph is rebuilt from scratch on each pipeline run. If pipeline runs are infrequent, the graph reflects an older state of the repository. Manual edits to code or documentation between runs are lost on the next rebuild.

**Affected phases:** [Phase 4](../planning/phase_4.md)

**Impact:** The graph becomes an unreliable source of truth. Users bypass the pipeline and edit files directly, which are overwritten on the next run.

**Mitigation:**
- Warn users when the pipeline detects manual edits that will be overwritten.
- Implement incremental graph updates in Phase 4 (not just full rebuilds).
- Audit trail: log when manual edits occurred and whether they were preserved or overwritten.
- Design the self-improvement cycle to detect and incorporate external changes.

**Trigger:** A diff between the generated `docs/` and the actual `docs/` contains changes not produced by the pipeline.

### Offline Ollama Limitations

**Description:** If the project uses Ollama for local LLM inference, model quality, speed, and hardware requirements may limit practical use. Smaller models may produce lower-quality output than cloud LLMs.

**Affected phases:** All

**Impact:** Slow pipeline execution. Lower-quality agent output. Users with limited hardware cannot run the pipeline effectively.

**Mitigation:**
- Support multiple LLM providers via the [Plugin System](../specifications/plugin_model.md) so users can choose local or cloud models.
- Document minimum hardware requirements for local inference.
- Test with at least two models (one small, one capable) during Phase 3.
- Allow users to specify different models for different agents.

**Trigger:** Pipeline round-trip time exceeds 30 minutes on a reasonable hardware configuration.

### Pipeline Performance

**Description:** The end-to-end pipeline may be too slow for practical iterative use. Ingestion, graph operations, LLM inference, and git operations compound into long runtimes.

**Affected phases:** [Phase 3](../planning/phase_3.md)

**Impact:** Users cannot iterate quickly. Long runs discourage usage.

**Mitigation:**
- Profile after Phase 3 and identify bottlenecks.
- Add incremental modes (ingest only changed files) in Phase 4.
- Support pipeline stages as independent subcommands so users can run only what they need.
- Cache intermediate outputs where possible.

**Trigger:** End-to-end pipeline run exceeds 5 minutes on the project's own `docs/` directory.

### Single Developer Bus Factor

**Description:** The project is developed by a single person. Knowledge, context, and decision history are concentrated.

**Affected phases:** All

**Impact:** If the developer is unavailable, progress stops. Onboarding a second contributor is slow.

**Mitigation:**
- Comprehensive documentation (this project's focus) serves as knowledge transfer.
- Keep commit messages descriptive and linked to planning documents.
- Document architectural decisions in [docs/architecture/](../architecture/overview.md).
- Encourage community contributions through clear contributing guidelines.

**Trigger:** Maintainer unavailable for more than 2 weeks.

## Risk Response Plan

| Risk | Response | Owner |
|---|---|---|
| LLM quality variance | Mitigate (quality gates, prompt iteration) | Phase 3 lead |
| Graph complexity explosion | Mitigate (bounds, profiling) | Phase 2 lead |
| AgentRQ API changes | Mitigate (abstraction layer, pinned version) | Phase 3 lead |
| User adoption friction | Mitigate (quick start, demo) | Project lead |
| Scope creep | Prevent (strict MVP scope) | Project lead |
| Knowledge graph staleness | Mitigate (incremental updates) | Phase 4 lead |
| Offline Ollama limitations | Mitigate (provider pluggability) | Phase 3 lead |
| Pipeline performance | Mitigate (profiling, incremental modes) | Phase 3 lead |
| Single developer bus factor | Accept / Mitigate (documentation) | Project lead |

## Open Questions

- Should risks be tracked in an issue tracker with owners and due dates, or remain as a planning document?
- What is the threshold for escalating a risk to a blocking issue?
- How often should the risk matrix be reviewed and updated?

## Assumptions

- Risks are identified proactively; new risks will be added as they are discovered.
- Mitigations are feasible within the project's resource constraints.
- The risk scoring (Likelihood x Impact) is a heuristic, not a rigorous calculation.
- Risk ownership implies monitoring, not necessarily full mitigation authority.

## Acceptance Criteria for This Document

- Each risk has likelihood, impact, and a concrete mitigation strategy.
- Risks are linked to the phase where they are most relevant.
- The document identifies triggering conditions for each risk.
- A response plan defines what happens when a risk materializes.
