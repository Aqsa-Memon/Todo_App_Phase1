<!--
SYNC IMPACT REPORT
==================
Version change: 0.0.0 → 1.0.0
Bump rationale: MAJOR - Initial constitution ratification establishing all core principles

Modified principles: N/A (initial creation)

Added sections:
- Core Principles (10 principles)
- Phase Governance
- Technology Constraints
- Quality Standards
- Governance

Removed sections: N/A (initial creation)

Templates requiring updates:
- ✅ plan-template.md - Constitution Check section references principles
- ✅ spec-template.md - Compatible with SDD workflow
- ✅ tasks-template.md - Compatible with phase-based approach

Follow-up TODOs: None
==================
-->

# Evolution of Todo Project Constitution

## Preamble

This constitution governs all development work across the **Evolution of Todo** project spanning
Phase I through Phase V. It establishes Spec-Driven Development (SDD) as the mandatory methodology
and defines immutable rules that all agents, humans, and processes MUST follow. This document is
the supreme governing authority for all project decisions.

## Core Principles

### I. Spec-Driven Development (MANDATORY)

All development work MUST follow the Spec-Driven Development workflow without exception:

1. **Constitution** → Establishes immutable project rules and principles
2. **Specification** → Defines feature requirements, user stories, acceptance criteria
3. **Plan** → Documents technical architecture, design decisions, structure
4. **Tasks** → Creates ordered, testable implementation units
5. **Implement** → Executes tasks according to approved specifications

**Non-Negotiable Rules:**
- No agent may write production code without an approved specification
- No agent may begin implementation without an approved task list
- All artifacts MUST be created in sequence; skipping stages is prohibited
- Changes to implementation MUST originate from spec-level refinements

### II. Agent Behavior Protocol

Agents operating within this project MUST adhere to the following behavioral constraints:

**Prohibited Actions:**
- Manual coding by humans that bypasses the SDD workflow
- Feature invention not documented in approved specifications
- Deviation from approved specifications during implementation
- Code-level refinements that should occur at spec level
- Implementing features from future phases

**Required Actions:**
- Agents MUST verify specification approval before writing code
- Agents MUST reference task IDs when implementing features
- Agents MUST halt and request clarification when specifications are ambiguous
- Agents MUST document all architectural decisions via ADR when significant

### III. Phase Governance

The Evolution of Todo project is organized into five strictly-scoped phases:

| Phase | Scope | Key Deliverables |
|-------|-------|------------------|
| I | Core Todo API | FastAPI backend, SQLModel entities, Neon DB integration |
| II | Agent Integration | OpenAI Agents SDK, MCP server implementation |
| III | Frontend | Next.js application, API integration |
| IV | Orchestration | Docker, Kubernetes, Kafka, Dapr integration |
| V | Advanced Features | Multi-tenancy, analytics, enterprise features |

**Phase Isolation Rules:**
- Each phase is strictly scoped by its approved specification
- Features defined in Phase N+1 MUST NOT be implemented in Phase N
- Architecture decisions MUST consider future phases but NOT implement them
- Cross-phase dependencies MUST be documented in the specification
- Phase advancement requires completion of all prior phase deliverables

### IV. Technology Stack (Immutable)

The following technology choices are fixed across all phases:

**Backend (All Phases):**
- Language: Python 3.11+
- Framework: FastAPI
- ORM: SQLModel
- Database: Neon (PostgreSQL)
- Testing: pytest

**Agent Layer (Phase II+):**
- Framework: OpenAI Agents SDK
- Protocol: Model Context Protocol (MCP)

**Frontend (Phase III+):**
- Framework: Next.js
- Language: TypeScript

**Infrastructure (Phase IV+):**
- Containerization: Docker
- Orchestration: Kubernetes
- Messaging: Kafka
- Distributed Runtime: Dapr

**Deviation Policy:**
- Technology substitutions require a formal ADR with justification
- Experimental technologies MUST be sandboxed in feature branches
- Production deployments MUST use approved stack components only

### V. Clean Architecture

All code MUST adhere to clean architecture principles:

**Layer Separation:**
- **Entities**: Core business objects with no external dependencies
- **Use Cases**: Application-specific business rules
- **Interface Adapters**: Controllers, presenters, gateways
- **Frameworks**: External tools, databases, UI frameworks

**Dependency Rule:**
- Dependencies MUST point inward only (outer layers depend on inner)
- Inner layers MUST NOT know about outer layer implementations
- Cross-layer communication MUST use interfaces/protocols

**Package Structure:**
```
src/
├── domain/          # Entities and business rules
├── application/     # Use cases and application services
├── infrastructure/  # Database, external APIs, frameworks
└── api/             # HTTP controllers, CLI interfaces
```

### VI. Stateless Services

Services MUST be designed for horizontal scalability:

**Requirements:**
- No in-memory session state between requests
- All state MUST be persisted to external stores (database, cache, queue)
- Services MUST be safe to restart at any time without data loss
- Each request MUST be independently processable

**Exceptions:**
- Connection pools and caches are permitted for performance
- Warmup state is permitted if recoverable from persistent storage

### VII. Separation of Concerns

Each component MUST have a single, well-defined responsibility:

**Boundaries:**
- API layer: Request/response handling, validation, serialization
- Service layer: Business logic orchestration
- Repository layer: Data persistence abstraction
- Domain layer: Business entities and rules

**Prohibited Patterns:**
- Business logic in API controllers
- Direct database access from controllers
- UI/presentation logic in services
- Cross-cutting concerns without proper abstraction

### VIII. Test-Driven Development

Testing is mandatory for all production code:

**Test Hierarchy:**
- **Contract Tests**: API endpoint behavior verification
- **Integration Tests**: Cross-component workflow verification
- **Unit Tests**: Individual function/method verification

**TDD Workflow (when tests requested):**
1. Write failing test that defines expected behavior
2. Implement minimum code to pass the test
3. Refactor while maintaining passing tests

**Coverage Requirements:**
- Critical paths: 100% coverage required
- Business logic: 80%+ coverage required
- Infrastructure adapters: Integration tests required

### IX. Observability

All services MUST be observable in production:

**Required Instrumentation:**
- Structured logging (JSON format) for all operations
- Request/response tracing with correlation IDs
- Performance metrics for critical operations
- Health check endpoints for orchestration

**Log Levels:**
- ERROR: Failures requiring immediate attention
- WARN: Degraded operations, potential issues
- INFO: Significant business events
- DEBUG: Detailed diagnostic information (disabled in production)

### X. Cloud-Native Readiness

All components MUST be designed for cloud deployment:

**Requirements:**
- 12-factor app compliance
- Configuration via environment variables
- Graceful shutdown handling
- Container-friendly (no host dependencies)
- Secrets management (no hardcoded credentials)

**Deployment Patterns:**
- Immutable deployments
- Rolling updates with health checks
- Feature flags for gradual rollout
- Backward-compatible API changes

## Phase Governance

### Phase Transition Rules

1. **Completion Criteria**: All tasks for current phase MUST be completed
2. **Specification Review**: Next phase specification MUST be approved
3. **Architecture Validation**: Technical design MUST pass constitution check
4. **No Regression**: Prior phase functionality MUST remain intact

### Phase Scope Protection

- Agents MUST reject requests to implement features from future phases
- If a future-phase feature is requested, agents MUST respond:
  "This feature belongs to Phase [N]. Current phase is [M].
   Please update the specification to include this in Phase [N] scope."
- Cross-phase architectural decisions MUST be documented in ADRs

## Technology Constraints

### Approved Dependencies

Dependencies MUST be from approved categories:

**Python Backend:**
- Web: FastAPI, Uvicorn, Starlette
- Database: SQLModel, SQLAlchemy, asyncpg
- Validation: Pydantic
- Testing: pytest, pytest-asyncio, httpx
- Utilities: python-dotenv, structlog

**Frontend (Phase III+):**
- Core: Next.js, React, TypeScript
- State: TBD via specification
- Testing: Jest, React Testing Library

**Infrastructure (Phase IV+):**
- Runtime: Docker, Kubernetes
- Messaging: Kafka, kafka-python
- Distributed: Dapr SDK

### Prohibited Patterns

- ORM bypass with raw SQL (except for migrations)
- Synchronous blocking calls in async contexts
- Global mutable state
- Circular imports between packages
- Hardcoded configuration values

## Quality Standards

### Code Quality Gates

All code MUST pass before merge:

1. **Linting**: Zero errors from configured linters
2. **Type Checking**: Full type coverage, no `Any` without justification
3. **Tests**: All tests passing, coverage thresholds met
4. **Security**: No known vulnerabilities in dependencies
5. **Documentation**: Public APIs documented

### Performance Standards

- API response time: < 200ms p95 for standard operations
- Database queries: < 50ms p95 for indexed queries
- Memory usage: Services MUST NOT exceed allocated limits
- Connection management: Proper pooling and cleanup

### Security Requirements

- Input validation on all external data
- SQL injection prevention via parameterized queries
- Authentication required for protected endpoints
- Secrets in environment variables only
- Audit logging for security-relevant operations

## Governance

### Amendment Process

1. **Proposal**: Submit proposed amendment with rationale
2. **Review**: Technical review for consistency with existing principles
3. **Approval**: Explicit approval required before amendment
4. **Documentation**: Update constitution with new version
5. **Propagation**: Update all dependent templates and artifacts

### Version Policy

Constitution follows semantic versioning:
- **MAJOR**: Backward-incompatible principle changes or removals
- **MINOR**: New principles added or existing principles expanded
- **PATCH**: Clarifications, typo fixes, non-semantic refinements

### Compliance Verification

- All PRs MUST include constitution compliance checklist
- Architecture decisions MUST reference applicable principles
- Violations MUST be documented and justified via ADR
- Periodic audits to ensure ongoing compliance

### Supremacy Clause

This constitution supersedes all other project documentation in case of conflict.
When specifications, plans, or tasks conflict with constitutional principles,
the constitution prevails and the conflicting artifact MUST be updated.

**Version**: 1.0.0 | **Ratified**: 2025-12-26 | **Last Amended**: 2025-12-26
