<!--
Version change: (initial) → 1.0.0
Modified principles:
- PROJECT_NAME: "[PROJECT_NAME]" -> "Multi-Phase AI-Native Software System Development"
- PRINCIPLE_1_NAME: "[PRINCIPLE_1_NAME]" -> "Phase-driven architecture"
- PRINCIPLE_2_NAME: "[PRINCIPLE_2_NAME]" -> "Simplicity first, scalability later"
- PRINCIPLE_3_NAME: "[PRINCIPLE_3_NAME]" -> "Clean software design"
- PRINCIPLE_4_NAME: "[PRINCIPLE_4_NAME]" -> "AI-native mindset"
Added sections:
- Key standards by phase
- Constraints
- Success criteria
Removed sections:
- [PRINCIPLE_5_NAME]
- [PRINCIPLE_6_NAME]
- [SECTION_3_NAME] (from template)
Templates requiring updates:
- .specify/templates/plan-template.md: ⚠ pending
- .specify/templates/spec-template.md: ⚠ pending
- .specify/templates/tasks-template.md: ⚠ pending
- .specify/templates/commands/*.md: ⚠ pending
Follow-up TODOs: None
-->
# Multi-Phase AI-Native Software System Development Constitution

## Core Principles

### Phase-driven architecture
Each phase must be independently functional and buildable
- Clear upgrade path from Phase I to Phase V
- No over-engineering in early phases

### Simplicity first, scalability later
Phase I must remain fully in-memory (no database, no persistence)
- Later phases may introduce databases, APIs, and distributed systems
- Each new technology must be justified by phase requirements

### Clean software design
Clear separation of concerns
- Modular, readable, and testable code
- Idiomatic usage of each technology (Python, FastAPI, Next.js, etc.)

### AI-native mindset
AI components treated as first-class system actors
- Clear boundaries between deterministic logic and AI-driven behavior
- Prompts, agents, and tools must be explicit and inspectable

## Key standards by phase

Phase I – In-Memory Python Console App
- Language: Python
- No database, no files, no external persistence
- All data stored in memory only
- Console-based interaction
- Focus on core domain logic and data models
- Compatible with Claude Code + Spec-Kit Plus workflow

Phase II – Full-Stack Web Application
- Frontend: Next.js
- Backend: FastAPI
- ORM: SQLModel
- Database: Neon (Postgres)
- Clean API contracts between frontend and backend
- Migration from in-memory models to persistent storage must be explicit

Phase III – AI-Powered Todo Chatbot
- OpenAI ChatKit
- Agents SDK
- Official MCP SDK
- Chatbot must interact with the existing system, not replace it
- AI actions must be constrained, explainable, and logged

Phase IV – Local Kubernetes Deployment
- Docker for containerization
- Minikube for local cluster
- Helm charts for deployment
- kubectl-ai and kagent for AI-assisted operations
- System must be runnable locally end-to-end

Phase V – Advanced Cloud Deployment
- Kafka for event streaming
- Dapr for service-to-service communication
- DigitalOcean DOKS for managed Kubernetes
- Cloud architecture must reflect production-grade best practices
- Observability and fault tolerance considered

## Constraints

- No premature introduction of cloud or distributed systems
- Each phase must build on the previous phase without breaking it
- Configuration and secrets must be clearly separated from code
- Clear documentation for running each phase independently

## Success criteria

- Phase I runs fully as an in-memory Python console application
- Each subsequent phase successfully extends the system
- Codebase remains understandable and maintainable across phases
- AI components behave predictably within defined boundaries
- Project can be demonstrated phase-by-phase without ambiguity.

## Governance
This constitution supersedes all other practices. Amendments require documentation, approval, and a migration plan. All Pull Requests and code reviews must verify compliance with these principles. Justification is required for any increase in system complexity.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
