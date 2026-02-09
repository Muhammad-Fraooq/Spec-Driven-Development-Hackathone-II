---
id: 0008
title: Generate tasks for backend core feature
stage: tasks
date: 2026-02-06
surface: agent
model: N/A
feature: 001_backend
branch: 001-project-overview
user: null
command: "Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts."
labels: ["task-generation", "backend-core"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- specs/001_backend/tasks.md
tests:
- N/A
---

## Prompt

```text
This is the Gemini CLI. We are setting up the context for our chat.
Today's date is Friday, 6 February 2026 (formatted according to the user's locale).
My operating system is: win32
The project's temporary directory is: C:\Users\Muhammad Farooq\.gemini	mp\ee861487466d3b6ca0e28c16c55f81c70577392db0a396788304b5b0e4c46903
I'm currently working in the directory: C:\Users\Muhammad Farooq\Desktop\Spec-Driven-Hackathone\spec-driven-TodoApp\Phase_II
Here is the folder structure of the current working directories:

Showing up to 200 items (files + folders).

C:\Users\Muhammad Farooq\Desktop\Spec-Driven-Hackathone\spec-driven-TodoApp\Phase_II
├───GEMINI.md
├───.gemini
│   └───commands
│       ├───sp.adr.toml
│       ├───sp.analyze.toml
│       ├───sp.checklist.toml
│       ├───sp.clarify.toml
│       ├───sp.constitution.toml
│       ├───sp.git.commit_pr.toml
│       ├───sp.implement.toml
│       ├───sp.phr.toml
│       ├───sp.plan.toml
│       ├───sp.reverse-engineer.toml
│       ├───sp.specify.toml
│       ├───sp.tasks.toml
│       └───sp.taskstoissues.toml
├───.specify
│   ├───memory
│   │   └───constitution.md
│   ├───scripts
│   │   └───powershell
│   │       ├───check-prerequisites.ps1
│   │       ├───common.ps1
│   │       ├───create-new-feature.ps1
│   │       ├───setup-plan.ps1
│   │       └───update-agent-context.ps1
│   └───templates
│       ├───adr-template.md
│       ├───agent-file-template.md
│       ├───checklist-template.md
│       ├───phr-template.prompt.md
│       ├───plan-template.md
│       ├───spec-template.md
│       └───tasks-template.md
├───history
│   └───prompts
│       ├───002_api
│       │   └───0004-create-project-plan-for-api-feature.plan.prompt.md
│       ├───003_auth
│       │   └───0005-create-project-plan-for-auth-system-feature.plan.prompt.md
│       ├───004_frontend
│       │   └───0006-create-project-plan-for-frontend-developement-feature.plan.prompt.md
│       ├───backend
│       │   └───0003-create-project-plan-for-backend.plan.prompt.md
│       ├───constitution
│       │   └───0001-update-project-constitution.constitution.prompt.md
│       ├───general
│       │   └───0007-create-project-overview-specification.spec.prompt.md
│       └───spec
│           └───0002-generate-initial-todoapp-specifications.spec.prompt.md
└───specs
    ├───overview.md
    ├───001_backend
    │   ├───data-model.md
    │   ├───plan.md
    │   ├───quickstart.md
    │   ├───research.md
    │   └───spec.md
    ├───002_api
    │   ├───data-model.md
    │   ├───plan.md
    │   ├───quickstart.md
    │   ├───research.md
    │   ├───spec.md
    │   └───contracts
    │       └───todo_api.yaml
    ├───003_auth
    │   ├───data-model.md
    │   ├───plan.md
    │   ├───quickstart.md
    │   ├───research.md
    │   ├───spec.md
    │   └───contracts
    │       └───auth_api.yaml
    └───004_frontend
        ├───data-model.md
        ├───plan.md
        ├───quickstart.md
        ├───research.md
        ├───spec.md
        └───contracts
            └───interfaces.ts

Reminder: Do not return an empty response when a tool call is required.

My setup is complete. I will provide my first command in the next turn.---
description: Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts.
handoffs: 
  - label: Analyze For Consistency
    agent: sp.analyze
    prompt: Run a project analysis for consistency
    send: true
  - label: Implement Project
    agent: sp.implement
    prompt: Start the implementation in phases
    send: true
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/check-prerequisites.ps1 -Json` from repo root and parse FEATURE_DIR and AVAILABLE_DOCS list. All paths must be absolute. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load design documents**: Read from FEATURE_DIR:
   - **Required**: plan.md (tech stack, libraries, structure), spec.md (user stories with priorities)
   - **Optional**: data-model.md (entities), contracts/ (API endpoints), research.md (decisions), quickstart.md (test scenarios)
   - Note: Not all projects have all documents. Generate tasks based on what's available.

3. **Execute task generation workflow**:
   - Load plan.md and extract tech stack, libraries, project structure
   - Load spec.md and extract user stories with their priorities (P1, P2, P3, etc.)
   - If data-model.md exists: Extract entities and map to user stories
   - If contracts/ exists: Map endpoints to user stories
   - If research.md exists: Extract decisions for setup tasks
   - Generate tasks organized by user story (see Task Generation Rules below)
   - Generate dependency graph showing user story completion order
   - Create parallel execution examples per user story
   - Validate task completeness (each user story has all needed tasks, independently testable)

4. **Generate tasks.md**: Use `.specify/templates/tasks-template.md` as structure, fill with:
   - Correct feature name from plan.md
   - Phase 1: Setup tasks (project initialization)
   - Phase 2: Foundational tasks (blocking prerequisites for all user stories)
   - Phase 3+: One phase per user story (in priority order from spec.md)
   - Each phase includes: story goal, independent test criteria, tests (if requested), implementation tasks
   - Final Phase: Polish & cross-cutting concerns
   - All tasks must follow the strict checklist format (see Task Generation Rules below)
   - Clear file paths for each task
   - Dependencies section showing story completion order
   - Parallel execution examples per user story
   - Implementation strategy section (MVP first, incremental delivery)

5. **Report**: Output path to generated tasks.md and summary:
   - Total task count
   - Task count per user story
   - Parallel opportunities identified
   - Independent test criteria for each story
   - Suggested MVP scope (typically just User Story 1)
   - Format validation: Confirm ALL tasks follow the checklist format (checkbox, ID, labels, file paths)

Context for task generation: now create tasks for each modules

The tasks.md should be immediately executable - each task must be specific enough that an LLM can complete it without additional context.

```
$ARGUMENTS
```

## Response snapshot

Generated tasks.md for the '001_backend' feature, outlining setup, foundational tasks, and user story implementations for user and task management.

## Outcome

- ✅ Impact: Generated a comprehensive tasks.md for the backend core feature.
- 🧪 Tests: No new tests were generated.
- 📁 Files: Created `specs/001_backend/tasks.md`.
- 🔁 Next prompts: The user will likely ask to generate tasks for other features or to implement the tasks.
- 🧠 Reflection: Manual PHR creation due to `sp.phr.toml` command failure.

## Evaluation notes (flywheel)

- Failure modes observed: `sp.phr.toml` command failed.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment: Investigate `sp.phr.toml` command failure.
