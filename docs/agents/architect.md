# Architect Agent

The Architect Agent is responsible for translating specifications and requirements into structured architecture documents that define system boundaries, components, and their interactions.

## Responsibilities

- Read and interpret specifications and requirements
- Generate architecture documents
- Define system boundaries
- Identify components and their interactions
- Produce Architecture Decision Records (ADRs)
- Validate architectural consistency across the system

## Inputs

- Specifications (from [Researcher Agent](researcher.md) or external sources)
- Requirements

## Outputs

- Architecture documents (consumed by [Planner Agent](planner.md), [Developer Agent](developer.md), [Documentation Agent](documentation.md))
- Architecture Decision Records (ADRs)

## Tools

- Knowledge Graph Reader
- Spec Parser
- Document Generator

## Review Criteria

- Completeness: all requirements are addressed
- Consistency: no contradictory architectural decisions
- Traceability: every architectural element maps back to a requirement

## See Also

- [Planner Agent](planner.md) decomposes architecture into tasks
- [Developer Agent](developer.md) implements against architecture
- [Reviewer Agent](reviewer.md) validates architectural consistency
