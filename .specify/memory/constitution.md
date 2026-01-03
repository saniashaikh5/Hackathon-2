<!--
Sync Impact Report:
- Version change: 1.1.1 -> 1.1.2
- Added sections: None
- Modified principles:
  - Principle I: Technology Stack (Conciseness)
  - Principle II: Scope Constraint (Conciseness)
  - Principle III: Test-First (Refined wording)
  - Principle IV: Integration Testing (Conciseness)
  - Principle V: Simplicity (Conciseness)
  - Principle VI: Observability (Conciseness)
  - Principle VII: Specification First (Conciseness)
  - Additional Constraints (Conciseness)
  - Development Workflow (Conciseness)
  - Governance (Conciseness)
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ⚠ .specify/templates/spec-template.md (Needs review for "Specification First" alignment)
  - ✅ .specify/templates/tasks-template.md
  - ✅ .specify/templates/commands/sp.constitution.md
  - ✅ .specify/templates/commands/sp.plan.md
  - ✅ .specify/templates/commands/sp.tasks.md
  - ✅ .specify/templates/commands/sp.implement.md
  - ⚠ GEMINI.md (Needs review for new principle)
  - ✅ quickstart.md
- Follow-up TODOs: None.
-->
# Todo CLI App (Phase I) Constitution

## Core Principles

### I. Technology Stack
Development MUST use Python 3.13.

### II. Scope Constraint
Implementation MUST NOT exceed Phase I features of the Todo CLI App, as defined by its product specification.

### III. Test-First (NON-NEGOTIABLE)
TDD is mandatory. Tests MUST be written, reviewed, and approved PRIOR to implementation. The Red-Green-Refactor cycle MUST be strictly enforced.

### IV. Integration Testing
Integration tests are REQUIRED for all new/changed library contracts, inter-service communication, and shared schemas.

### V. Simplicity
Adherence to YAGNI principles is MANDATORY. Solutions MUST be simple, avoiding premature optimization.

### VI. Observability
Structured logging is REQUIRED for all components to ensure debuggability.

### VII. Specification First
All features and architectural decisions MUST be formally documented in a specification (e.g., `spec.md`, `plan.md`) and APPROVED by stakeholders BEFORE any implementation. This documentation serves as the single source of truth.

## Additional Constraints
None currently defined.

## Development Workflow
Development MUST follow a spec-driven approach, utilizing `sp.plan`, `sp.tasks`, and `sp.implement` commands.

## Governance
This Constitution is the supreme authority. Amendments REQUIRE documented approval and a migration plan. All PRs and reviews MUST verify compliance.

**Version**: 1.1.2 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-03