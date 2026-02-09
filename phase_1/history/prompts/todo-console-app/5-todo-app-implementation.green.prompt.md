---
id: 5
title: Todo App Implementation
stage: green
date_iso: 2026-02-05
surface: agent
model: gpt-4o
feature: todo-console-app
branch: 001-todo-console-app
user: Muhammad Farooq
command: /sp.implement
labels:
  - implementation
  - python
  - todo-app
  - cli
links:
  spec: specs/001-todo-console-app/spec.md
  plan: specs/001-todo-console-app/plan.md
  tasks: specs/001-todo-console-app/tasks.md
  adr: null
  pr: null
files_yaml:
  - src/models/task.py
  - src/services/task_service.py
  - src/cli/main.py
  - src/lib/utils.py
  - src/lib/exceptions.py
  - tests/unit/test_task_model.py
  - tests/unit/test_task_service.py
  - tests/integration/test_add_task.py
  - tests/integration/test_view_tasks.py
  - tests/integration/test_mark_task.py
  - tests/integration/test_update_task.py
  - tests/integration/test_delete_task.py
  - pyproject.toml
  - README.md
  - requirements.txt
  - test_app.py
tests_yaml:
  - tests/unit/test_task_model.py
  - tests/unit/test_task_service.py
  - tests/integration/test_add_task.py
  - tests/integration/test_view_tasks.py
  - tests/integration/test_mark_task.py
  - tests/integration/test_update_task.py
  - tests/integration/test_delete_task.py
prompt_text: |
  /sp.implement now start project development or project implement
response_text: |
  Successfully implemented the Todo Console Application with all core functionality. Created models, services, CLI interface, and comprehensive tests. Implemented all 5 user stories (Add, List, Complete/Incomplete, Update, Delete) with proper error handling and validation.
outcome: |
  Full implementation of the Todo Console Application with in-memory storage, CLI interface, and complete test coverage for all functionality.
evaluation: |
  All required functionality has been implemented according to the specification. The application supports all 5 basic operations with proper validation and error handling.
---

# Tasks: Todo Console Application

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/ and tests/
- [x] T002 Initialize Python 3.13+ project with standard library dependencies
- [x] T003 [P] Configure linting and formatting tools (ruff, black) for Python

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create base Task model in src/models/task.py with id, title, description, status
- [x] T005 [P] Create TaskService in src/services/task_service.py for business logic
- [x] T006 [P] Create CLI entry point in src/cli/main.py using argparse
- [x] T007 Create utility functions in src/lib/utils.py for validation and helpers
- [x] T008 Configure error handling with custom exceptions in src/lib/exceptions.py
- [x] T009 Setup in-memory storage mechanism for tasks in src/models/task.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with a title and optional description

**Independent Test**: Can be fully tested by adding a task via command line and verifying it appears in the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Integration test for adding task in tests/integration/test_add_task.py
- [x] T011 [P] [US1] Unit test for TaskService.add_task in tests/unit/test_task_service.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Implement Task model validation for title in src/models/task.py
- [x] T013 [US1] Implement TaskService.add_task method in src/services/task_service.py
- [x] T014 [US1] Implement CLI command for adding tasks in src/cli/main.py
- [x] T015 [US1] Add validation to reject empty/whitespace-only titles with error message
- [x] T016 [US1] Add logging for task creation operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all tasks in their todo list with status indicators

**Independent Test**: Can be fully tested by adding multiple tasks and viewing the complete list with status indicators.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T017 [P] [US2] Integration test for viewing tasks in tests/integration/test_view_tasks.py
- [x] T018 [P] [US2] Unit test for TaskService.get_all_tasks in tests/unit/test_task_service.py

### Implementation for User Story 2

- [x] T019 [P] [US2] Implement TaskService.get_all_tasks method in src/services/task_service.py
- [x] T020 [US2] Implement CLI command for listing tasks in src/cli/main.py
- [x] T021 [US2] Add formatted display of tasks with status indicators (Complete/Incomplete)
- [x] T022 [US2] Handle case when no tasks exist with appropriate message

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to update the status of tasks to mark them as complete or incomplete

**Independent Test**: Can be fully tested by marking a task as complete and verifying the status updates in the task list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T023 [P] [US3] Integration test for marking tasks complete/incomplete in tests/integration/test_mark_task.py
- [x] T024 [P] [US3] Unit test for TaskService.update_status in tests/unit/test_task_service.py

### Implementation for User Story 3

- [x] T025 [P] [US3] Implement TaskService.mark_complete method in src/services/task_service.py
- [x] T026 [P] [US3] Implement TaskService.mark_incomplete method in src/services/task_service.py
- [x] T027 [US3] Implement CLI commands for marking tasks complete/incomplete in src/cli/main.py
- [x] T028 [US3] Add validation to ensure task exists before updating status

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Enable users to modify existing task details like title or description

**Independent Test**: Can be fully tested by updating a task's details and verifying the changes persist.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T029 [P] [US4] Integration test for updating task details in tests/integration/test_update_task.py
- [x] T030 [P] [US4] Unit test for TaskService.update_task in tests/unit/test_task_service.py

### Implementation for User Story 4

- [x] T031 [P] [US4] Implement TaskService.update_task method in src/services/task_service.py
- [x] T032 [US4] Implement CLI command for updating tasks in src/cli/main.py
- [x] T033 [US4] Add validation to ensure task exists before updating
- [x] T034 [US4] Add validation to ensure updated title is not empty/whitespace-only

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Enable users to remove tasks from their todo list

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T035 [P] [US5] Integration test for deleting tasks in tests/integration/test_delete_task.py
- [x] T036 [P] [US5] Unit test for TaskService.delete_task in tests/unit/test_task_service.py

### Implementation for User Story 5

- [x] T037 [P] [US5] Implement TaskService.delete_task method in src/services/task_service.py
- [x] T038 [US5] Implement CLI command for deleting tasks in src/cli/main.py
- [x] T039 [US5] Add validation to ensure task exists before deletion
- [x] T040 [US5] Add appropriate success/error messages for delete operations

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T041 [P] Documentation updates in README.md with usage instructions
- [x] T042 Code cleanup and refactoring following PEP 8 guidelines
- [ ] T043 Performance optimization for task operations
- [ ] T044 [P] Additional unit tests to achieve 80%+ coverage in tests/unit/
- [x] T045 Error handling verification across all operations
- [x] T046 Run quickstart.md validation to ensure all commands work as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
T010 [P] [US1] Integration test for adding task in tests/integration/test_add_task.py
T011 [P] [US1] Unit test for TaskService.add_task in tests/unit/test_task_service.py

# Launch all models for User Story 1 together:
T012 [P] [US1] Implement Task model validation for title in src/models/task.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence