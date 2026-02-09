---
id: 0012
title: Implement Backend API with FastAPI and SQLModel
stage: implement
date: 2026-02-07
surface: agent
model: gemini-1.5-flash
feature: backend
branch: main
user: current_user
command: /sp.implement You are a senior backend engineer, Python architect, and API designer. Project: Todo Full-Stack Web Application – Phase II (Backend) Objective: Initialize and implement a production-ready backend using FastAPI, SQLModel, Neon Serverless PostgreSQL, and uv — starting from project initialization. You MUST start from uv initialization and continue step by step. Do NOT skip steps. TECH STACK - Python 3.13+ - Package Manager: uv - Backend Framework: FastAPI - ORM: SQLModel - Database: Neon Serverless PostgreSQL - Authentication: Better Auth (JWT-based) - Env Management: python-dotenv - Password Hashing: passlib[bcrypt] - Tokens: python-jose - Testing: pytest, pytest-asyncio, httpx FUNCTIONAL REQUIREMENTS 1. Multi-user Todo system 2. User-based task isolation 3. RESTful API design 4. Clean architecture (models, schemas, services, routers) 5. Auth-protected endpoints 6. Persistent database storage 7. Full test coverage (unit + integration) 8. Frontend-ready for Next.js App Router API ENDPOINTS GET    /api/{user_id}/tasks POST   /api/{user_id}/tasks GET    /api/{user_id}/tasks/{id} PUT    /api/{user_id}/tasks/{id} DELETE /api/{user_id}/tasks/{id} PATCH  /api/{user_id}/tasks/{id}/complete IMPLEMENTATION ORDER (MANDATORY) STEP 1: uv Initialization - Create backend directory - Run `uv init` - Explain generated files - Set Python version STEP 2: Dependency Installation - Install runtime dependencies using uv - Install auth & security dependencies - Install test dependencies - Explain purpose of each dependency STEP 3: Project Structure Create the following structure: app/ main.py config.py database.py models/ user.py task.py schemas/ user.py task.py services/ auth_service.py task_service.py routers/ auth.py tasks.py dependencies/ auth.py utils/ security.py tests/ conftest.py test_models.py test_services.py test_auth.py test_tasks.py STEP 4: Configuration - Load environment variables from .env - Support Neon PostgreSQL - Separate test and production configs STEP 5: Database Layer - SQLModel engine - Session dependency - Table creation logic - Test database override STEP 6: Models - User model (id, email, password_hash, created_at) - Task model (id, user_id, title, description, completed, created_at) - Proper indexes and relationships - Model tests STEP 7: Schemas - UserCreate, UserRead - TaskCreate, TaskRead, TaskUpdate - Validation tests STEP 8: Security Utilities - Password hashing & verification - JWT creation & decoding - Unit tests for security - Unit tests for security STEP 9: Service Layer - Auth service (register, login) - Task service (CRUD + complete toggle) - Business logic only (no FastAPI here) - Service tests STEP 10: Authentication Dependencies - Token validation - Current user dependency - User isolation enforcement - Unauthorized access tests STEP 11: Routers - Auth router (signup, login) - Task router (all CRUD endpoints) - Proper HTTP status codes - Integration tests using httpx STEP 12: Main Application - FastAPI app initialization - Router inclusion - Startup events STEP 13: Testing Setup - pytest configuration - conftest.py with DB/session overrides - Isolated test runs STEP 14: Run & Verify - uvicorn run command - pytest run command - Swagger UI usage RULES - Follow clean architecture - Write production-grade code - Explain briefly after each step - Do NOT skip steps - Assume this backend will be used by a Next.js frontend - Implement everything sequentially BEGIN NOW Start with STEP 1: uv initialization and backend setup
labels: ["backend","fastapi","sqlmodel","implementation","tests","security"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - backend/.python-version
 - backend/.env
 - backend/app/main.py
 - backend/app/config.py
 - backend/app/database.py
 - backend/app/models/user.py
 - backend/app/models/task.py
 - backend/app/schemas/user.py
 - backend/app/schemas/task.py
 - backend/app/services/auth_service.py
 - backend/app/services/task_service.py
 - backend/app/routers/auth.py
 - backend/app/routers/tasks.py
 - backend/app/dependencies/auth.py
 - backend/app/utils/security.py
 - backend/tests/conftest.py
 - backend/tests/test_models.py
 - backend/tests/test_services.py
 - backend/tests/test_auth.py
 - backend/tests/test_tasks.py
tests:
 - backend/tests/test_models.py
 - backend/tests/test_services.py
 - backend/tests/test_auth.py
 - backend/tests/test_tasks.py
---

## Prompt

/sp.implement You are a senior backend engineer, Python architect, and API designer.

Project:
Todo Full-Stack Web Application – Phase II (Backend)

Objective:
Initialize and implement a production-ready backend using FastAPI, SQLModel,
Neon Serverless PostgreSQL, and uv — starting from project initialization.

You MUST start from uv initialization and continue step by step.
Do NOT skip steps.

--------------------------------------------------
TECH STACK
--------------------------------------------------
- Python 3.13+
- Package Manager: uv
- Backend Framework: FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT-based)
- Env Management: python-dotenv
- Password Hashing: passlib[bcrypt]
- Tokens: python-jose
- Testing: pytest, pytest-asyncio, httpx

--------------------------------------------------
FUNCTIONAL REQUIREMENTS
--------------------------------------------------
1. Multi-user Todo system
2. User-based task isolation
3. RESTful API design
4. Clean architecture (models, schemas, services, routers)
5. Auth-protected endpoints
6. Persistent database storage
7. Full test coverage (unit + integration)
8. Frontend-ready for Next.js App Router

--------------------------------------------------
API ENDPOINTS
--------------------------------------------------
GET    /api/{user_id}/tasks
POST   /api/{user_id}/tasks
GET    /api/{user_id}/tasks/{id}
PUT    /api/{user_id}/tasks/{id}
DELETE /api/{user_id}/tasks/{id}
PATCH  /api/{user_id}/tasks/{id}/complete

--------------------------------------------------
IMPLEMENTATION ORDER (MANDATORY)
--------------------------------------------------

STEP 1: uv Initialization
- Create backend directory
- Run `uv init`
- Explain generated files
- Set Python version

STEP 2: Dependency Installation
- Install runtime dependencies using uv
- Install auth & security dependencies
- Install test dependencies
- Explain purpose of each dependency

STEP 3: Project Structure
Create the following structure:

app/
  main.py
  config.py
  database.py
  models/
    user.py
    task.py
  schemas/
    user.py
    task.py
  services/
    auth_service.py
    task_service.py
  routers/
    auth.py
    tasks.py
  dependencies/
    auth.py
  utils/
    security.py

tests/
  conftest.py
  test_models.py
  test_services.py
  test_auth.py
  test_tasks.py

STEP 4: Configuration
- Load environment variables from .env
- Support Neon PostgreSQL
- Separate test and production configs

STEP 5: Database Layer
- SQLModel engine
- Session dependency
- Table creation logic
- Test database override

STEP 6: Models
- User model (id, email, password_hash, created_at)
- Task model (id, user_id, title, description, completed, created_at)
- Proper indexes and relationships
- Model tests

STEP 7: Schemas
- UserCreate, UserRead
- TaskCreate, TaskRead, TaskUpdate
- Validation tests

STEP 8: Security Utilities
- Password hashing & verification
- JWT creation & decoding
- Unit tests for security

STEP 9: Service Layer
- Auth service (register, login)
- Task service (CRUD + complete toggle)
- Business logic only (no FastAPI here)
- Service tests

STEP 10: Authentication Dependencies
- Token validation
- Current user dependency
- User isolation enforcement
- Unauthorized access tests

STEP 11: Routers
- Auth router (signup, login)
- Task router (all CRUD endpoints)
- Proper HTTP status codes
- Integration tests using httpx

STEP 12: Main Application
- FastAPI app initialization
- Router inclusion
- Startup events

STEP 13: Testing Setup
- pytest configuration
- conftest.py with DB/session overrides
- Isolated test runs

STEP 14: Run & Verify
- uvicorn run command
- pytest run command
- Swagger UI usage

--------------------------------------------------
RULES
--------------------------------------------------
- Follow clean architecture
- Write production-grade code
- Explain briefly after each step
- Do NOT skip steps
- Assume this backend will be used by a Next.js frontend
- Implement everything sequentially

--------------------------------------------------
BEGIN NOW
--------------------------------------------------
Start with STEP 1: uv initialization and backend setup

## Response snapshot

The backend API for the Todo application has been fully implemented according to the provided specifications. This included:

1.  **Project Initialization (STEP 1)**: Initialized a `uv` project in a `backend` directory and set the Python version.
2.  **Dependency Installation (STEP 2)**: Installed all runtime (`fastapi`, `uvicorn`, `sqlmodel`, `psycopg2-binary`, `python-dotenv`, `passlib[bcrypt]`, `python-jose[cryptography]`) and test (`pytest`, `httpx`, `pytest-asyncio`) dependencies.
3.  **Project Structure (STEP 3)**: Created a clean, production-grade folder structure for the `app/` and `tests/` directories, including subdirectories for models, schemas, services, routers, dependencies, and utilities.
4.  **Configuration & Environment (STEP 4)**: Implemented `config.py` to load environment variables from `.env` and defined settings for development, testing, and production, specifically for `DATABASE_URL` and `SECRET_KEY`.
5.  **Database Layer (STEP 5)**: Implemented `database.py` with SQLModel `create_engine`, `get_session` dependency, and `create_db_and_tables` for schema initialization, with specific handling for a test database.
6.  **Models (SQLModel) (STEP 6)**: Defined `User` and `Task` models with appropriate fields, relationships, and indexes in `app/models/user.py` and `app/models/task.py`.
7.  **Schemas (Pydantic / SQLModel) (STEP 7)**: Created `UserCreate`, `UserRead`, `UserLogin`, `TaskCreate`, `TaskRead`, and `TaskUpdate` schemas in `app/schemas/user.py` and `app/schemas/task.py`.
8.  **Security Utilities (STEP 8)**: Implemented password hashing, verification, and JWT creation/validation functions in `app/utils/security.py`.
9.  **Service Layer (STEP 9)**: Developed `AuthService` (user registration, authentication, token creation) and `TaskService` (CRUD operations, task completion toggle) in `app/services/auth_service.py` and `app/services/task_service.py`.
10. **Authentication Dependencies (STEP 10)**: Implemented `get_current_user` dependency in `app/dependencies/auth.py` for token validation and user retrieval.
11. **API Routers (STEP 11)**: Created `auth.py` (register, login) and `tasks.py` (CRUD, complete toggle) API routers with proper HTTP status codes.
12. **Main Application (STEP 12)**: Initialized the FastAPI application in `app/main.py`, included the routers, and added a startup event to create database tables.
13. **Testing Setup (STEP 13)**: Centralized `pytest` configuration and common fixtures (session, client) in `tests/conftest.py` and refactored all individual test files (`test_models.py`, `test_services.py`, `test_auth.py`, `test_tasks.py`) to utilize these shared fixtures.
14. **Run & Verify (STEP 14)**: Provided commands for running the application (`uvicorn`) and tests (`pytest`), along with an explanation of how to use Swagger UI for API interaction and testing.

## Outcome

- ✅ Impact: The complete backend API for the Todo application has been implemented, fulfilling all functional requirements and technical specifications.
- 🧪 Tests: Comprehensive unit tests were written for models, schemas, security utilities, and services. Integration tests were implemented for authentication and task management API routers, covering happy paths, error cases, and unauthorized/cross-user access. All tests are configured to run via `pytest` and use a centralized `conftest.py` for setup.
- 📁 Files: All specified files and directories have been created and populated with production-quality code.
- 🔁 Next prompts: The user can now proceed with further development, such as database migrations, frontend integration, deployment, or additional feature implementation.
- 🧠 Reflection: The step-by-step approach ensured that each component was built and tested incrementally, leading to a robust and verifiable implementation. The use of `conftest.py` for centralized testing setup greatly improved test maintainability and reduced redundancy.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable, as tests are part of the implementation rather than external checks.
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
