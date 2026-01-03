# Tasks: Todo CLI Application (Phase I)

**Input**: Design documents from `specs/001-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: This plan assumes a TDD approach (as per Constitution). Tests are included for user stories, and their specific content is derived from `spec.md`.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
  - Feature-specific code: `src/todo_app/`
  - Feature-specific tests: `tests/unit/todo_app/`, `tests/integration/todo_app/`

---

## Phase 1: Setup (Feature Specific)

**Purpose**: Addressing research questions and setting up feature-specific directories.

- [X] T001 Address Research: Decide on Primary CLI Framework and Data Validation Library based on `specs/001-todo-cli/research.md`.
- [X] T002 Address Research: Confirm Specific Target OS support based on `specs/001-todo-cli/research.md`.
- [X] T003 Install chosen CLI framework (e.g., `typer`) and data validation library (e.g., `pydantic`).
- [X] T004 Create `src/todo_app/` directory for the application's core logic.
- [X] T005 Create `tests/unit/todo_app/` and `tests/integration/todo_app/` for feature-specific tests.

---

## Phase 2: Foundational (Feature Specific)

**Purpose**: Core data model, persistence, and business logic services.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T006 Define `TodoItem` data model using the chosen data validation library in `src/todo_app/models.py`.
- [X] T007 Implement `TodoRepository` for local file persistence in `src/todo_app/repository.py`.
- [X] T008 Implement `TodoService` to manage business logic for Todo items in `src/todo_app/services.py`.

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel.

---

## Phase 3: User Story 1 - Create a Todo Item (P1) 🎯 MVP

**Goal**: As a user, I want to be able to add a new todo item with a title and an optional description, so I can keep track of my tasks.

**Independent Test**: Can create a todo item and view it in the list (once View functionality is also implemented). For this story, creation is testable via persistence.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation.**

- [X] T009 [US1] Unit test for `TodoItem` creation logic in `tests/unit/todo_app/test_models.py`.
- [X] T010 [US1] Unit test for `TodoRepository.add` functionality in `tests/unit/todo_app/test_repository.py`.
- [X] T011 [US1] Unit test for `TodoService.create_todo` logic in `tests/unit/todo_app/test_services.py`.
- [X] T012 [US1] Integration test for CLI `add` command in `tests/integration/todo_app/test_cli_add.py`.

### Implementation for User Story 1

- [X] T013 [P] [US1] Implement `TodoItem` creation in `src/todo_app/models.py` (e.g., initialization, validation).
- [X] T014 [US1] Implement `TodoRepository.add` method in `src/todo_app/repository.py` to persist new todo items.
- [X] T015 [US1] Implement `TodoService.create_todo` method in `src/todo_app/services.py` to orchestrate creation.
- [X] T016 [US1] Integrate `TodoService.create_todo` into CLI for `add` command in `src/cli.py`.

**Checkpoint**: User Story 1 should be fully functional and testable independently.

---

## Phase 4: User Story 2 - View Todo Items (P1)

**Goal**: As a user, I want to be able to view a list of all my todo items, so I can see what I need to do.

**Independent Test**: Can view a list of created todo items via the CLI.

### Tests for User Story 2

- [X] T017 [US2] Unit test for `TodoRepository.get_all` functionality in `tests/unit/todo_app/test_repository.py`.
- [X] T018 [US2] Unit test for `TodoService.get_all_todos` logic in `tests/unit/todo_app/test_services.py`.
- [X] T019 [US2] Integration test for CLI `list` command in `tests/integration/todo_app/test_cli_list.py`.

### Implementation for User Story 2

- [X] T020 [US2] Implement `TodoRepository.get_all` method in `src/todo_app/repository.py` to retrieve all todo items.
- [X] T021 [US2] Implement `TodoService.get_all_todos` method in `src/todo_app/services.py` to fetch todo items.
- [X] T022 [US2] Integrate `TodoService.get_all_todos` into CLI for `list` command in `src/cli.py`.

**Checkpoint**: User Stories 1 AND 2 should both work independently.

---

## Phase 5: User Story 3 - Mark Todo Item as Complete (P2)

**Goal**: As a user, I want to be able to mark a todo item as complete, so I can track my progress.

**Independent Test**: Can mark a specific todo item as complete via the CLI and verify its status.

### Tests for User Story 3

- [X] T023 [US3] Unit test for `TodoRepository.update` functionality (status change) in `tests/unit/todo_app/test_repository.py`.
- [X] T024 [US3] Unit test for `TodoService.complete_todo` logic in `tests/unit/todo_app/test_services.py`.
- [X] T025 [US3] Integration test for CLI `complete` command in `tests/integration/todo_app/test_cli_complete.py`.

### Implementation for User Story 3

- [X] T026 [US3] Implement `TodoRepository.update` method (specifically for status change) in `src/todo_app/repository.py`.
- [X] T027 [US3] Implement `TodoService.complete_todo` method in `src/todo_app/services.py` to update todo status.
- [X] T028 [US3] Integrate `TodoService.complete_todo` into CLI for `complete` command in `src/cli.py`.

**Checkpoint**: All user stories should now be independently functional.

---

## Phase 6: User Story 4 - Delete Todo Item (P2)

**Goal**: As a user, I want to be able to remove a todo item, so I can get rid of finished or irrelevant tasks.

**Independent Test**: Can delete a specific todo item from the list via the CLI and verify its absence.

### Tests for User Story 4

- [X] T029 [US4] Unit test for `TodoRepository.delete` functionality in `tests/unit/todo_app/test_repository.py`.
- [X] T030 [US4] Unit test for `TodoService.delete_todo` logic in `tests/unit/todo_app/test_services.py`.
- [X] T031 [US4] Integration test for CLI `delete` command in `tests/integration/todo_app/test_cli_delete.py`.

### Implementation for User Story 4

- [X] T032 [US4] Implement `TodoRepository.delete` method in `src/todo_app/repository.py` to remove todo items.
- [X] T033 [US4] Implement `TodoService.delete_todo` method in `src/todo_app/services.py` to handle deletion logic.
- [X] T034 [US4] Integrate `TodoService.delete_todo` into CLI for `delete` command in `src/cli.py`.

**Checkpoint**: All user stories should now be independently functional.

---

## Final Phase: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories, deployment, and overall quality.

- [X] T035 Review and refine `specs/001-todo-cli/quickstart.md`.
- [X] T036 Implement comprehensive error handling and user feedback for CLI operations in `src/cli.py`.
- [X] T037 Code cleanup, refactoring, and adherence to style guides (`black`, `flake8`) across `src/todo_app/`.
- [X] T038 Generate user-facing documentation for CLI commands in a `docs/` directory.

---

## Dependencies & Execution Order

### Phase Dependencies

-   **Setup (Phase 1)**: No dependencies - can start immediately.
-   **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
-   **User Stories (Phase 3+)**: All depend on Foundational phase completion.
    -   User stories can then proceed in parallel (if staffed).
    -   Or sequentially in priority order (P1 → P2 → P3 → P4).
-   **Polish (Final Phase)**: Depends on all desired user stories being complete.

### User Story Dependencies

-   **User Story 1 (P1 - Create)**: Can start after Foundational (Phase 2) - No explicit dependencies on other stories.
-   **User Story 2 (P1 - View)**: Can start after Foundational (Phase 2) - Ideally follows US1 to view created items.
-   **User Story 3 (P2 - Complete)**: Can start after Foundational (Phase 2) - Depends on US1 for items to complete.
-   **User Story 4 (P2 - Delete)**: Can start after Foundational (Phase 2) - Depends on US1 for items to delete.

### Within Each User Story

-   Tests MUST be written and FAIL before implementation.
-   Models should be defined before services that use them.
-   Services should be implemented before CLI commands that invoke them.
-   Core implementation should precede integration.
-   A story is considered complete before moving to the next priority.

### Parallel Opportunities

-   Setup tasks (Phase 1) marked [P] can run in parallel.
-   Foundational tasks (Phase 2) marked [P] can run in parallel.
-   Once Foundational phase completes, user stories can start in parallel (if team capacity allows and dependencies are managed).
-   Tests for a user story marked [P] can run in parallel.
-   Different user stories can be worked on in parallel by different team members (e.g., one on US1, another on US2).

---

## Parallel Example: User Story 1

```bash
# Assuming tests are in place and failing:
# (These commands are illustrative and depend on actual implementation)

# Tests:
# Task: "Unit test for TodoItem creation logic in tests/unit/todo_app/test_models.py"
# Task: "Unit test for TodoRepository.add functionality in tests/unit/todo_app/test_repository.py"
# Task: "Unit test for TodoService.create_todo logic in tests/unit/todo_app/test_services.py"
# Task: "Integration test for CLI `add` command in tests/integration/todo_app/test_cli_add.py"

# Implementation:
# Task: "Implement TodoItem creation in src/todo_app/models.py"
# Task: "Implement TodoRepository.add method in src/todo_app/repository.py"
# Task: "Implement TodoService.create_todo method in src/todo_app/services.py"
# Task: "Integrate TodoService.create_todo into CLI for `add` command in src/cli.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 & 2)

1.  Complete Phase 1: Setup
2.  Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3.  Complete Phase 3: User Story 1 (Create)
4.  Complete Phase 4: User Story 2 (View)
5.  **STOP and VALIDATE**: Test US1 and US2 independently
6.  Deploy/demo if ready (basic Todo CLI functionality)

### Incremental Delivery

1.  Complete Setup + Foundational → Foundation ready
2.  Add User Story 1 (Create) → Test independently → Deploy/Demo (Partial MVP)
3.  Add User Story 2 (View) → Test independently → Deploy/Demo (Full MVP!)
4.  Add User Story 3 (Complete) → Test independently → Deploy/Demo
5.  Add User Story 4 (Delete) → Test independently → Deploy/Demo
6.  Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1.  Team completes Setup + Foundational together
2.  Once Foundational is done:
    - Developer A: User Story 1 (Create) & 2 (View)
    - Developer B: User Story 3 (Complete)
    - Developer C: User Story 4 (Delete)
3.  Stories complete and integrate independently.

---

## Notes

-   [P] tasks = different files, no dependencies
-   [Story] label maps task to specific user story for traceability
-   Each user story should be independently completable and testable
-   Verify tests fail before implementing
-   Commit after each task or logical group
-   Stop at any checkpoint to validate story independently
-   Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
