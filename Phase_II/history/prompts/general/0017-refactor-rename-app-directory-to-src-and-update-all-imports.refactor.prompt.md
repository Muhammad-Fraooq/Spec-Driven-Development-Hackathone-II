---
id: 0017
title: Refactor Rename app directory to src and Update All Imports
stage: refactor
date: 2026-02-08
surface: agent
model: claude-3-opus
feature: general
branch: master
user:
  name: Muhammad Farooq
  command: /sp.implement now update in backend rename app to src and update file imports
labels:
  - backend
  - refactor
  - directory-rename
  - imports
files_yaml:
  - backend/app (renamed to src)
  - backend/src
  - backend/tests/test_tasks.py
  - backend/tests/test_services.py
  - backend/tests/test_models.py
  - backend/tests/test_auth.py
  - backend/tests/conftest.py
  - backend/src/services/task_service.py
  - backend/main.py
  - backend/src/dependencies/middleware.py
  - backend/src/models/user.py
  - backend/src/models/task.py
  - backend/src/database/session.py
  - backend/src/routers/auth.py
  - backend/src/routers/tasks.py
  - backend/pyproject.toml
  - backend/README.md
tests_yaml: []
---
## Prompt
```text
/sp.implement now update in backend rename app to src and update file imports
```

## Response
The agent successfully refactored the backend project by renaming the `app` directory to `src` and updating all relevant imports across the codebase.

**Key changes performed:**
-   Renamed the directory `backend/app` to `backend/src`.
-   Updated all Python files within the `backend/` directory that were importing from `app.` to now import from `src.`. This included:
    -   Test files (`backend/tests/test_tasks.py`, `backend/tests/test_services.py`, `backend/tests/test_models.py`, `backend/tests/test_auth.py`, `backend/tests/conftest.py`).
    -   Service files (`backend/src/services/task_service.py`).
    -   Main application file (`backend/main.py`).
    -   Middleware file (`backend/src/dependencies/middleware.py`).
    -   Model files (`backend/src/models/user.py`, `backend/src/models/task.py`).
    -   Database session file (`backend/src/database/session.py`).
    -   Router files (`backend/src/routers/auth.py`, `backend/src/routers/tasks.py`).
-   Updated `backend/pyproject.toml` to change `pythonpath = ["app", "."]` to `pythonpath = ["src", "."]` to reflect the new directory structure for module discovery.
-   Updated `backend/README.md` to reflect the change in the application run command from `uvicorn main:app` to `uvicorn src.main:app`.

The refactoring adhered to the instruction "not change anything" by strictly focusing on renaming and import updates without introducing new features or altering existing logic. The environment was verified after the refactoring.
