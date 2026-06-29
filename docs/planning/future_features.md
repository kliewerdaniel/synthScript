# Future Features

**Status:** Not planned
**Dependencies:** [MVP](../planning/mvp.md)
**Target:** Post-MVP roadmap

This document catalogs features explicitly deferred beyond the [MVP](../planning/mvp.md). Each feature is described with its motivation, rough scope, and any dependencies. These are not commitments -- they are candidates for the post-MVP roadmap.

## Web UI

A web-based interface providing visual access to the knowledge graph, pipeline status, task queue, and approval workflow.

**Motivation:** Lower the barrier for non-CLI users; provide visual graph exploration.

**Scope:** Dashboard, graph viewer, task management, approval UI, pipeline logs.

**Dependencies:** [MVP](../planning/mvp.md), [Persistent Graph Storage](../planning/technical_debt.md#in-memory-graph-vs-persistent-storage)

**Cross-references:** [Advanced Graph Visualization](#advanced-graph-visualization)

## Real-Time Collaboration

Multiple users can view the same knowledge graph, inspect pipeline runs, and participate in approvals simultaneously. Requires shared graph state and synchronization.

**Motivation:** Enable team workflows where PM, architect, and developer interact with the same specification.

**Scope:** Shared graph sessions, live approval notifications, collaborative editing of planning documents.

**Dependencies:** [Web UI](#web-ui), [Persistent Graph Storage](../planning/technical_debt.md#in-memory-graph-vs-persistent-storage)

## Multi-Repo Support

The knowledge graph spans multiple repositories, with cross-repo edges for dependencies, shared specifications, and coordinated releases.

**Motivation:** Real-world projects span multiple repositories (microservices, libraries, documentation sites).

**Scope:** Cross-repo ingestion, graph merging, coordinated planning across repos, cross-repo approval gates.

**Dependencies:** [MVP](../planning/mvp.md), [Plugin System](../specifications/plugin_model.md)

**Architecture reference:** [Knowledge Graph](../architecture/knowledge_graph.md)

## Advanced Graph Visualization

Interactive, renderable graph views with node filtering, edge inspection, subgraph extraction, and export to visualization formats (SVG, PNG, interactive HTML).

**Motivation:** The graph is the central mental model of the system; visual exploration improves comprehension.

**Scope:** Graph rendering engine (D3.js, vis.js, or similar), node/edge filtering, search, layout algorithms, export.

**Dependencies:** [Web UI](#web-ui)

## Auto PR Creation

Instead of committing directly, the pipeline creates a pull request on GitHub, GitLab, or Bitbucket with a structured description, linked task IDs, and reviewer assignment.

**Motivation:** Align with standard code review workflows; enable CI gates before merge.

**Scope:** Forge API integration (GitHub, GitLab, Bitbucket), PR description generation, reviewer suggestion, draft PR support.

**Dependencies:** [MVP](../planning/mvp.md), [Git Commit Automation](../planning/phase_3.md)

## CI/CD Integration

The pipeline runs as a step in CI/CD workflows (GitHub Actions, GitLab CI, Jenkins). Non-interactive approval mode, environment-specific configuration, artifact publishing.

**Motivation:** Automate specification-driven development in CI pipelines.

**Scope:** CI runner adaptation, environment variable configuration, non-interactive approval (auto-approve or based on gates), test execution, deployment triggers.

**Dependencies:** [Auto PR Creation](#auto-pr-creation)

**Cross-references:** [Risks](../planning/risks.md#user-adoption-friction)

## Plugin Marketplace

A registry of community-contributed plugins for LLM providers, documentation generators, testing frameworks, deployment targets, and graph databases.

**Motivation:** Build an ecosystem around the plugin system; allow the community to extend the pipeline.

**Scope:** Plugin registry, versioning, dependency resolution, installation CLI command, plugin templates.

**Dependencies:** [Plugin System](../specifications/plugin_model.md) (in MVP)

**Cross-references:** [Technical Debt](../planning/technical_debt.md#plugin-system-maturity)

## Multi-Language Support

The pipeline generates documentation and specifications in multiple languages. Knowledge graph content is annotated with locale metadata.

**Motivation:** International teams need specifications in their preferred language.

**Scope:** Locale-aware graph nodes, translation workflow (LLM-based), locale fallback, parallel documentation generation.

**Dependencies:** [MVP](../planning/mvp.md), [Plugin System](../specifications/plugin_model.md)

## Vector Search Across Knowledge Graph

Embedding-based semantic search over graph node content, enabling natural-language queries like "find the specification that defines error handling."

**Motivation:** As the graph grows, text search becomes insufficient; semantic search improves discoverability.

**Scope:** Embedding generation, vector storage, similarity search, hybrid (keyword + vector) search.

**Dependencies:** [Plugin System](../specifications/plugin_model.md), optional [Persistent Graph Storage](../planning/technical_debt.md#in-memory-graph-vs-persistent-storage)

## Prioritization Matrix

| Feature | Value | Effort | Complexity | Dependencies |
|---|---|---|---|---|
| Web UI | High | High | High | MVP, Graph Storage |
| Real-Time Collaboration | Medium | Very High | Very High | Web UI |
| Multi-Repo Support | High | High | High | MVP |
| Advanced Graph Visualization | Medium | Medium | Medium | Web UI |
| Auto PR Creation | High | Medium | Medium | MVP |
| CI/CD Integration | High | Medium | Medium | MVP, Auto PR |
| Plugin Marketplace | Medium | High | High | Plugin System |
| Multi-Language Support | Low | Medium | Medium | MVP |
| Vector Search | Medium | Medium | Medium | Plugin System |

## Open Questions

- Should any of these features be promoted to MVP if early user feedback demands them?
- What is the criteria for choosing which feature to implement first post-MVP?
- Should the plugin marketplace be open to third-party contributions from day one, or curated?
- Is multi-repo support better handled at the graph level or the pipeline level?

## Assumptions

- Post-MVP development priorities will be informed by real user feedback.
- The MVP plugin system is extensible enough to support all listed features.
- Vector search depends on the embedding provider being pluggable.

## Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Post-MVP features never get implemented due to lack of resources | The project remains at MVP capability | Prioritize highest-value features; design MVP architecture to not preclude future features |
| Early adoption of a feature changes the architecture in ways that complicate others | Future features become harder to add | Keep loose coupling; defer architectural commitment until implementation is imminent |
| User demand focuses on a feature not listed here | Roadmap is misaligned with user needs | Treat this document as living; review and revise based on feedback |
