# Developer Agent

The Developer Agent implements working software from specifications, architecture, and task plans, following project conventions and producing test-covered artifacts.

## Responsibilities

- Implement code from specifications and plans
- Write unit, integration, and end-to-end tests
- Follow project conventions and style guides
- Produce working, buildable artifacts
- Update documentation as code changes

## Inputs

- Tasks and milestones (from [Planner Agent](planner.md))
- Specifications and architecture (from [Architect Agent](architect.md))

## Outputs

- Source code (reviewed by [Reviewer Agent](reviewer.md))
- Tests
- Documentation updates (handled by [Documentation Agent](documentation.md))

## Review Criteria

- Code quality: readability, maintainability, adherence to conventions
- Test coverage: sufficient to validate functionality
- Specification compliance: implementation matches requirements

## See Also

- [Architect Agent](architect.md) defines the architectural boundaries
- [Planner Agent](planner.md) provides the task plan
- [Reviewer Agent](reviewer.md) reviews produced artifacts
- [Documentation Agent](documentation.md) updates docs from code changes
