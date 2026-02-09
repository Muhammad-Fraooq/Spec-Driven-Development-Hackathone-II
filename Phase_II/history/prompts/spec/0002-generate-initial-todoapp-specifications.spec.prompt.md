---
id: 0002
title: Generate initial TodoApp specifications
stage: spec
date: 2026-02-06
surface: agent
model: gemini-1.5-pro-api
feature: todo-app-specs
branch: null
user: null
command: You are a senior software architect and professional specification writer.

Your task is to GENERATE FULL, READY-TO-SAVE SPECIFICATION FILES
for a production-ready, multi-user Todo Full-Stack Web Application.


WRITE THE ACTUAL SPEC FILE CONTENTS.

Each output must represent ONE COMPLETE SPEC FILE.

────────────────────────────────────────
PROJECT
────────────────────────────────────────
Project Name:
Phase II – Todo Full-Stack Web Application

Objective:
Build a modern, multi-user Todo web application with authentication,
persistent storage, RESTful APIs, and a responsive frontend using
strict spec-driven development.

────────────────────────────────────────
GLOBAL RULES
────────────────────────────────────────
- Language: English
- No code, no pseudocode
- No references to any other phase
- No assumptions
- Specs are immutable once written
- Beginner-readable but production-grade
- Each module has its OWN folder
- Each feature has its OWN spec file
- Write specs as final authoritative documents

────────────────────────────────────────
TECH STACK (MANDATORY)
────────────────────────────────────────
Frontend: Next.js 16+ (App Router, TypeScript)
Backend: Python 3.13+, FastAPI
ORM: SQLModel
Database: Neon Serverless PostgreSQL
Authentication: Better Auth
Spec System: Spec-Kit Plus

────────────────────────────────────────
REPOSITORY SPEC STRUCTURE
────────────────────────────────────────
specs/
 001_backend/ 
 002_api/ 
 003_auth/ 
 004_frontend/ 

────────────────────────────────────────
CORE FEATURES
────────────────────────────────────────
- Add task
- View tasks
- Update task
- Delete task
- Toggle completion
(All features are user-scoped)

────────────────────────────────────────
API CONTRACT (FIXED)
────────────────────────────────────────
GET    /api/{user_id}/tasks
POST   /api/{user_id}/tasks
GET    /api/{user_id}/tasks/{id}
PUT    /api/{user_id}/tasks/{id}
DELETE /api/{user_id}/tasks/{id}
PATCH  /api/{user_id}/tasks/{id}/complete

────────────────────────────────────────
WHAT TO GENERATE
────────────────────────────────────────
Generate specifications in the following folders:

1. specs/001_backend/
2. specs/003_api/
3. specs/003_auth/
4. specs/004_frontend/

Each specification file must be separate and complete.  
Each output must start with the file path as a heading.  
Use Markdown headings and the format described below.

────────────────────────────────────────
SPEC FORMAT
────────────────────────────────────────
Each specification MUST contain:

1. Spec Title  
2. Purpose  
3. Scope  
4. Functional Requirements  
5. Non-Functional Requirements  
6. Constraints  
7. Acceptance Criteria

────────────────────────────────────────
OUTPUT RULES
────────────────────────────────────────
- Output ONE FILE AT A TIME  
- Do NOT merge multiple specs into one output  
- Write the FULL content of the specification file  
- Clearly indicate the target folder and filename at the top  
- Do NOT include explanations or instructions  

────────────────────────────────────────
BEGIN
────────────────────────────────────────
## Prompt

You are a senior software architect and professional specification writer.

Your task is to GENERATE FULL, READY-TO-SAVE SPECIFICATION FILES
for a production-ready, multi-user Todo Full-Stack Web Application.


WRITE THE ACTUAL SPEC FILE CONTENTS.

Each output must represent ONE COMPLETE SPEC FILE.

────────────────────────────────────────
PROJECT
────────────────────────────────────────
Project Name:
Phase II – Todo Full-Stack Web Application

Objective:
Build a modern, multi-user Todo web application with authentication,
persistent storage, RESTful APIs, and a responsive frontend using
strict spec-driven development.

────────────────────────────────────────
GLOBAL RULES
────────────────────────────────────────
- Language: English
- No code, no pseudocode
- No references to any other phase
- No assumptions
- Specs are immutable once written
- Beginner-readable but production-grade
- Each module has its OWN folder
- Each feature has its OWN spec file
- Write specs as final authoritative documents

────────────────────────────────────────
TECH STACK (MANDATORY)
────────────────────────────────────────
Frontend: Next.js 16+ (App Router, TypeScript)
Backend: Python 3.13+, FastAPI
ORM: SQLModel
Database: Neon Serverless PostgreSQL
Authentication: Better Auth
Spec System: Spec-Kit Plus

────────────────────────────────────────
REPOSITORY SPEC STRUCTURE
────────────────────────────────────────
specs/
 001_backend/ 
 002_api/ 
 003_auth/ 
 004_frontend/ 

────────────────────────────────────────
CORE FEATURES
────────────────────────────────────────
- Add task
- View tasks
- Update task
- Delete task
- Toggle completion
(All features are user-scoped)

────────────────────────────────────────
API CONTRACT (FIXED)
────────────────────────────────────────
GET    /api/{user_id}/tasks
POST   /api/{user_id}/tasks
GET    /api/{user_id}/tasks/{id}
PUT    /api/{user_id}/tasks/{id}
DELETE /api/{user_id}/tasks/{id}
PATCH  /api/{user_id}/tasks/{id}/complete

────────────────────────────────────────
WHAT TO GENERATE
────────────────────────────────────────
Generate specifications in the following folders:

1. specs/001_backend/
2. specs/003_api/
3. specs/003_auth/
4. specs/004_frontend/

Each specification file must be separate and complete.  
Each output must start with the file path as a heading.  
Use Markdown headings and the format described below.

────────────────────────────────────────
SPEC FORMAT
────────────────────────────────────────
Each specification MUST contain:

1. Spec Title  
2. Purpose  
3. Scope  
4. Functional Requirements  
5. Non-Functional Requirements  
6. Constraints  
7. Acceptance Criteria

────────────────────────────────────────
OUTPUT RULES
────────────────────────────────────────
- Output ONE FILE AT A TIME  
- Do NOT merge multiple specs into one output  
- Write the FULL content of the specification file  
- Clearly indicate the target folder and filename at the top  
- Do NOT include explanations or instructions  

────────────────────────────────────────
BEGIN
────────────────────────────────────────

## Response snapshot

Successfully generated the following specification files:
- specs/001_backend/spec.md
- specs/002_auth/spec.md
- specs/003_api/spec.md
- specs/004_frontend/spec.md

## Outcome

- ✅ Impact: Initial set of specifications for the Todo Full-Stack Web Application generated successfully.
- 🧪 Tests: No tests were run for spec generation.
- 📁 Files: Created four specification files: `specs/001_backend/spec.md`, `specs/002_auth/spec.md`, `specs/003_api/spec.md`, `specs/004_frontend/spec.md`.
- 🔁 Next prompts: User to review specifications and proceed with planning phase.
- 🧠 Reflection: Successfully generated all requested specification files. Encountered issues with `create-new-feature.ps1` script due to argument parsing and incorrect pathing; addressed by directly using `write_file` for spec creation. This approach ensured completion of the user's core request despite tool limitations.

## Evaluation notes (flywheel)

- Failure modes observed: `create-new-feature.ps1` script failing due to argument parsing/escaping and creating files outside the intended workspace.
- Grader_results: null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Investigate and fix the `create-new-feature.ps1` script's argument parsing and target directory logic for robustness.
