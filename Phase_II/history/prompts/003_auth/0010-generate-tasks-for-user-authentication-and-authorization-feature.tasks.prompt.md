---
id: 0010
title: Generate tasks for User Authentication and Authorization feature
stage: tasks
date: 2026-02-06
surface: agent
model: N/A
feature: 003_auth
branch: 001-project-overview
user: null
command: "Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts."
labels: ["task-generation", "authentication", "authorization"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- specs/003_auth/tasks.md
tests:
- N/A
---

## Prompt

```text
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
   - Parallel execution examples per story
   - Implementation strategy section (MVP first, incremental delivery)

5. **Report**: Output path to generated tasks.md and summary:
   - Total task count
   - Task count per user story
   - Parallel opportunities identified
   - Independent test criteria for each story
   - Suggested MVP scope (typically just User Story 1)
   - Format validation: Confirm ALL tasks follow the checklist format (checkbox, ID, labels, file paths)

Context for task generation: now create tasks for more modules

The tasks.md should be immediately executable - each task must be specific enough that an LLM can complete it without additional context.
```

## Response snapshot

Generated tasks.md for the '003_auth' feature, outlining authentication structure, core integration, and user story implementations for registration, login, token validation, and logout.

## Outcome

- ✅ Impact: Generated a comprehensive tasks.md for the User Authentication and Authorization feature.
- 🧪 Tests: No new tests were generated.
- 📁 Files: Created `specs/003_auth/tasks.md`.
- 🔁 Next prompts: The user will likely ask to generate tasks for other features or to implement the tasks.
- 🧠 Reflection: Manual PHR creation due to `sp.phr.toml` command failure.

## Evaluation notes (flywheel)

- Failure modes observed: `sp.phr.toml` command failed.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment: Investigate `sp.phr.toml` command failure.
