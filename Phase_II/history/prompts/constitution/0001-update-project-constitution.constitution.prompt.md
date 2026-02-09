---
id: 0001
title: Update project constitution
stage: constitution
date: 2026-02-06
surface: agent
model: gemini-1.5-pro-api
feature: none
branch: null
user: null
command: /sp.constitution
labels: ["constitution", "initial-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- .specify/memory/constitution.md
tests:
null
---

## Prompt

/sp.constitution <!--
Sync Impact Report:
- Version change: → 0.1.0
- Modified principles: - Web Application Development (Added) - RESTful API Endpoints (Added) - Responsive Frontend Interface (Added) - Data Persistence (Added) - Authentication & Authorization (Added) - Spec-Driven Development (Added)
- Added sections: Technology Stack, API Endpoints
- Removed sections: None
- Templates requiring updates: - @.specify/templates/plan-template.md ⚠ pending - @.specify/templates/spec-template.md ⚠ pending - @.specify/templates/tasks-template.md ⚠ pending - .specify/templates/commands/*.md ⚠ pending
- Follow-up TODOs: None
-->
# Phase II: Todo Full-Stack Web Application Constitution

## Core Principles

### I. Web Application Development
Every feature from the Basic Level functionality MUST be implemented as a modern multi-user web application with persistent storage.

### II. RESTful API Endpoints
All backend functionalities MUST be exposed via well-defined RESTful API endpoints, adhering to the specified methods and descriptions.

### III. Responsive Frontend Interface
The frontend MUST be built as a responsive web application using Next.js 16+ (App Router) to ensure optimal user experience across various devices.

### IV. Data Persistence
Data MUST be stored persistently using the SQLModel ORM, connected to a Neon Serverless PostgreSQL database.

### V. Authentication & Authorization
User authentication, including signup and signin functionalities, MUST be implemented using Better Auth. Access to user-specific data MUST be properly authorized.

### VI. Spec-Driven Development
Development MUST follow a Spec-Driven Development approach, leveraging Gemini Cli Code and Spec-Kit Plus for specification, planning, and task management.

## Technology Stack

The project MUST adhere to the following technology stack:
- **Frontend**: Next.js 16+ (App Router)
- **Backend**: Python FastAPI
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Spec-Driven**: Gemini Cli + Spec-Kit Plus
- **Authentication**: Better Auth

## API Endpoints

The following RESTful API endpoints MUST be implemented:
- **GET /api/{user_id}/tasks**: List all tasks for a specific user.
- **POST /api/{user_id}/tasks**: Create a new task for a specific user.
- **GET /api/{user_id}/tasks/{id}**: Get details of a specific task for a user.
- **PUT /api/{user_id}/tasks/{id}**: Update a specific task for a user.
- **DELETE /api/{user_id}/tasks/{id}**: Delete a specific task for a user.
- **PATCH /api/{user_id}/tasks/{id}/complete**: Toggle the completion status of a specific task for a user.

## Governance
This Constitution outlines the foundational principles and technical directives for the "Phase II: Todo Full-Stack Web Application" project. It supersedes all other practices where conflicts arise. Amendments require documentation, approval, and a clear migration plan. All Pull Requests and code reviews MUST verify compliance with these principles. Any deviation from the specified technology stack or architectural patterns MUST be justified and approved by the project lead.

**Version**: 0.1.0 | **Ratified**: 2026-02-06 | **Last Amended**: 2026-02-06  write this

## Response snapshot

New version: 0.1.0 (initial constitution)
Files flagged for manual follow-up:
- .specify/templates/plan-template.md (pending update)
- .specify/templates/spec-template.md (pending update)
- .specify/templates/tasks-template.md (pending update)
- .specify/templates/commands/*.md (pending update)

Suggested commit message: docs: amend constitution to v0.1.0 (initial project constitution)

PHR ID: 0001
PHR Path: history/prompts/constitution/0001-update-project-constitution.constitution.prompt.md
PHR Stage: constitution
PHR Title: Update project constitution

## Outcome

- ✅ Impact: Project constitution successfully updated and synchronized.
- 🧪 Tests: No tests were run for this constitution update.
- 📁 Files: Updated `.specify/memory/constitution.md`.
- 🔁 Next prompts: User to proceed with feature implementation based on the updated constitution.
- 🧠 Reflection: Successfully updated the project constitution. Faced a minor issue with exact matching of old_string in replace tool due to subtle differences in template content. Resolved by re-reading the file to get the exact old_string.

## Evaluation notes (flywheel)

- Failure modes observed: Mismatch of old_string in replace tool due to subtle template differences.
- Grader_results: null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
