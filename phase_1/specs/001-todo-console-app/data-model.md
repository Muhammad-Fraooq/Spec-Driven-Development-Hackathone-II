# Data Model: Todo Console Application

**Feature**: Todo Console Application
**Date**: 2026-02-05
**Author**: Spec-Kit Plus

## Overview

This document defines the data model for the Todo Console Application, including entities, relationships, validation rules, and state transitions.

## Core Entities

### Task Entity

**Definition**: The primary entity representing a single todo item in the application.

**Attributes**:
- `id` (UUID/string): Unique identifier for the task; auto-generated upon creation
- `title` (string): Required title of the task; must not be empty or whitespace-only
- `description` (string, optional): Optional detailed description of the task
- `status` (enum: "Complete"|"Incomplete"): Current status of the task; defaults to "Incomplete"
- `created_at` (datetime): Timestamp when the task was created
- `updated_at` (datetime): Timestamp when the task was last modified

**Validation Rules**:
- `id`: Must be unique within the application instance
- `title`: Must be a non-empty string after trimming whitespace
- `title`: Maximum length of 255 characters
- `description`: Optional, maximum length of 1000 characters
- `status`: Must be one of the allowed values ("Complete", "Incomplete")

**State Transitions**:
- `Incomplete` → `Complete`: When user marks task as complete
- `Complete` → `Incomplete`: When user marks task as incomplete

## Data Relationships

### Task Relationships

The Task entity is standalone with no direct relationships to other entities in this application. However, it's conceptually related to:

- **Application Context**: Tasks exist within the context of a single application run (in-memory storage)
- **User Operations**: Tasks are subject to CRUD operations initiated by the user

## Data Storage

### In-Memory Structure

Tasks are stored in-memory using a dictionary structure:
- Keys: Task IDs (unique identifiers)
- Values: Task objects containing all attributes

**Example Structure**:
```python
{
    "task_id_1": {
        "id": "task_id_1",
        "title": "Buy groceries",
        "description": "Milk, bread, eggs",
        "status": "Incomplete",
        "created_at": "2026-02-05T10:00:00Z",
        "updated_at": "2026-02-05T10:00:00Z"
    },
    "task_id_2": {
        "id": "task_id_2",
        "title": "Finish report",
        "description": "Complete quarterly report",
        "status": "Complete",
        "created_at": "2026-02-05T10:05:00Z",
        "updated_at": "2026-02-05T11:30:00Z"
    }
}
```

## Data Operations

### Supported Operations

1. **Create Task**
   - Generates a unique ID
   - Sets creation timestamp
   - Initializes status to "Incomplete"
   - Validates title is not empty

2. **Read Task(s)**
   - Retrieve single task by ID
   - Retrieve all tasks
   - Filter tasks by status

3. **Update Task**
   - Modify title, description, or status
   - Updates modification timestamp
   - Validates changes meet requirements

4. **Delete Task**
   - Remove task from storage
   - Invalidates the task ID

## Data Validation

### Input Validation

All data entering the system undergoes validation:

- **Title Validation**: 
  - Check for non-empty after whitespace removal
  - Verify length constraints
  - Sanitize content if necessary

- **Status Validation**:
  - Verify status is one of allowed values
  - Case-insensitive comparison

- **ID Validation**:
  - For update/delete operations, verify ID exists
  - For all operations, validate ID format

### Error Conditions

- Attempting to create a task with an empty title
- Attempting to update/delete a non-existent task
- Providing an invalid status value
- Exceeding character limits for title or description