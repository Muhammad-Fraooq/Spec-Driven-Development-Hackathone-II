---

description: "Task list for Backend Core feature implementation"
---

# Tasks: Backend Core

**Input**: Design documents from `/specs/001_backend/`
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

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create Python project structure for `backend/app/` and `backend/tests/`
- [ ] T002 Initialize `uv` project with `requirements.txt` in `backend/`
- [ ] T003 Configure `pytest` for testing in `backend/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Implement basic `SQLModel` configuration for Neon PostgreSQL (connection string, engine) in `backend/app/database.py`
- [ ] T005 Create base `SQLModel` definitions for common fields (e.g., `id`, `created_at`, `updated_at`) in `backend/app/models/base.py`
- [ ] T006 Add initial database migration setup (e.g., `alembic` or `sqlmodel`'s `create_all`) in `backend/app/database/`
- [ ] T007 Implement configuration management in `backend/app/config.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User and Task Management (Priority: P1) 🎯 MVP

**Goal**: The backend system shall fully manage user accounts and user-specific todo tasks, ensuring data integrity.

**Independent Test**:
- AC1: Successful creation of a user account results in a unique user identifier being returned and the user being retrievable.
- AC2: A new task can be successfully created and associated with a specific user.
- AC3: All tasks associated with a given user can be retrieved accurately and completely.
- AC4: A specific task's details can be retrieved using its unique identifier and associated user ID.
- AC5: An existing task's attributes can be updated successfully, reflecting the changes upon retrieval.
- AC6: A task can be successfully deleted, and subsequent attempts to retrieve it by the same user return a "not found" status.
- AC7: The completion status of a task can be toggled, and the updated status is correctly reflected when the task is retrieved.
- AC8: The backend system effectively maps SQLModel entities to the underlying PostgreSQL database, ensuring data consistency.

### Implementation for User Story 1

- [ ] T008 [US1] Define `User` SQLModel schema in `backend/app/models/user.py`
- [ ] T009 [US1] Define `Task` SQLModel schema, with a foreign key to `User`, in `backend/app/models/task.py`
- [ ] T010 [US1] Define `User` schemas for request/response (e.g., `UserCreate`, `UserRead`) in `backend/app/schemas/user.py`
- [ ] T011 [US1] Define `Task` schemas for request/response (e.g., `TaskCreate`, `TaskRead`) in `backend/app/schemas/task.py`
- [ ] T012 [US1] Implement `TaskService` (CRUD for tasks, associated with users) in `backend/app/services/task_service.py`
- [ ] T013 [US1] Implement `tasks` router with endpoints for Task management in `backend/app/routers/tasks.py`
- [ ] T014 [US1] Include `tasks` router in `backend/app/main.py`
- [ ] T015 [P] [US1] Write unit tests for `User` model (`backend/tests/unit/test_user_model.py`)
- [ ] T016 [P] [US1] Write unit tests for `Task` model (`backend/tests/unit/test_task_model.py`)
- [ ] T017 [P] [US1] Write integration tests for `TaskService` (`backend/tests/integration/test_task_service.py`)
- [ ] T018 [P] [US1] Write integration tests for `tasks` router endpoints (`backend/tests/integration/test_tasks_router.py`)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Final Phase: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T019 Implement basic logging configuration (`backend/app/main.py` or `backend/app/config.py`)
- [ ] T020 Add a basic health check endpoint in `backend/app/main.py`
- [ ] T021 Ensure code quality with a linter (e.g., `ruff` or `flake8`) configuration (`pyproject.toml` or similar)
- [ ] T022 Update `README.md` with backend setup and run instructions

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
Task: "Write unit tests for `User` model (`backend/tests/unit/test_user_model.py`)"
Task: "Write unit tests for `Task` model (`backend/tests/unit/test_task_model.py`)"
Task: "Write integration tests for `TaskService` (`backend/tests/integration/test_task_service.py`)"
Task: "Write integration tests for `tasks` router endpoints (`backend/tests/integration/test_tasks_router.py`)"

# Launch all models for User Story 1 together:
Task: "Define `User` SQLModel schema in `backend/app/models/user.py`"
Task: "Define `Task` SQLModel schema, with a foreign key to `User`, in `backend/app/models/task.py`"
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
3. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2 (if there were more stories)
   - Developer C: User Story 3 (if there were more stories)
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
