# Reviewer Agent

The Reviewer Agent examines artifacts produced by other agents for correctness, style, security, and completeness, providing actionable feedback and approval decisions.

## Responsibilities

- Review code for correctness and style
- Review documentation for completeness and clarity
- Identify security vulnerabilities
- Ensure test coverage is adequate
- Provide actionable, specific feedback
- Approve or request changes

## Inputs

- Source code and tests (from [Developer Agent](developer.md))
- Documentation (from [Documentation Agent](documentation.md) and [Editor Agent](editor.md))

## Outputs

- Review comments
- Approval or rejection decisions

## Review Criteria

- Correctness: logic is sound and meets requirements
- Style adherence: follows project conventions
- Security: no vulnerabilities introduced
- Test coverage: adequate to validate changes
- Documentation quality: clear and complete

## See Also

- [Developer Agent](developer.md) produces artifacts for review
- [Documentation Agent](documentation.md) produces documentation for review
- [Editor Agent](editor.md) polishes documentation before final review
- [Architect Agent](architect.md) validates architectural consistency separately
