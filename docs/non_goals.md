# Non-Goals

The following are explicitly out of scope for SpecWeave AgentRQ:

## User Interface / Visualization

No graphical user interface will be built. No web dashboard, no charting, no interactive graph visualization. The system is CLI-only. Graph data is inspectable via CLI commands and raw file inspection.

## Real-Time Collaboration

The system does not support real-time multi-user collaboration. No WebSocket-based live editing, no shared cursors, no collaborative document editing. Collaboration happens asynchronously through Git.

## Native Mobile Applications

No iOS, Android, or other mobile platform applications. The system runs on desktop and server operating systems where Python, Ollama, and AgentRQ can be installed.

## Cloud-Hosted Service

The system will not be offered as a SaaS platform. There is no cloud-hosted version, no managed service, no multi-tenant deployment. The system is designed for local-first, self-hosted operation.

## General-Purpose Agent Framework

SpecWeave AgentRQ is not a general-purpose agent framework. It does not provide a generic API for building arbitrary agent workflows. It is purpose-built for the specific cycle of specification-driven software development through knowledge graphs.

## Replacing Human Review

The system does not eliminate human judgment. Human approval checkpoints are a core part of the execution graph. The system facilitates, tracks, and enforces review processes but does not replace human decision-making in approvals.

## Multi-Language Support Beyond English Documents

Documentation and specifications are written in English. The knowledge graph parser, SynthScript grammar, and SpecWeave compiler process English-language content. Internationalization and localization are not addressed.

## Additional Non-Goals

- **Real-time streaming** -- No live output streaming from coding agents. Artifacts are reviewed after completion.
- **Automated deployment** -- The system generates code but does not deploy it to production environments.
- **CI/CD integration** -- No built-in integration with CI/CD pipelines (though the CLI can be invoked from CI/CD scripts).
- **Package management** -- The system does not manage runtime dependencies of the target repository.
- **Monitoring and alerting** -- No production monitoring, no alerting, no uptime tracking for the generated software.

See [goals.md](goals.md) for what the system does aim to achieve and [constraints.md](constraints.md) for design constraints.
