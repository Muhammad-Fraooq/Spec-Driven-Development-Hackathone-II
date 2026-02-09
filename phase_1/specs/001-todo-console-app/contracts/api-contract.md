# API Contract: Todo Console Application

**Feature**: Todo Console Application
**Date**: 2026-02-05
**Author**: Spec-Kit Plus
**Version**: 1.0.0

## Overview

This document specifies the API contracts for the Todo Console Application. It defines the command-line interface, input/output formats, and error handling patterns.

## Command Structure

The application follows a standard CLI pattern:

```
todo <command> [options] [arguments]
```

## Commands and Specifications

### 1. Add Task Command

**Command**: `add`
**Description**: Adds a new task to the todo list
**Usage**: `todo add <title> [--description DESCRIPTION]`

#### Parameters
- `title` (string, required): The title of the task to add
- `--description` or `-d` (string, optional): A detailed description of the task

#### Examples
```bash
todo add "Buy groceries"
todo add "Finish report" --description "Complete the quarterly report"
```

#### Expected Output
On success:
```
Task added successfully
ID: <generated-id>
Title: Buy groceries
Status: Incomplete
```

#### Error Cases
- Empty or whitespace-only title: Returns error message and exits with code 1
- Invalid characters in title: Returns error message and exits with code 1

### 2. List Tasks Command

**Command**: `list`
**Description**: Displays all tasks in the todo list
**Usage**: `todo list [--status STATUS]`

#### Parameters
- `--status` (string, optional): Filter tasks by status (Complete/Incomplete/All)

#### Examples
```bash
todo list
todo list --status Complete
todo list --status Incomplete
```

#### Expected Output
```
ID    | Title              | Status      | Description
------|--------------------|-------------|------------------
1     | Buy groceries      | Incomplete  | Milk, bread, eggs
2     | Finish report      | Complete    | Complete quarterly report
```

#### Error Cases
- No tasks exist: Shows appropriate message

### 3. Complete Task Command

**Command**: `complete`
**Description**: Marks a task as complete
**Usage**: `todo complete <task-id>`

#### Parameters
- `task-id` (string, required): The ID of the task to mark as complete

#### Examples
```bash
todo complete 1
```

#### Expected Output
On success:
```
Task 1 marked as complete
```

#### Error Cases
- Invalid task ID: Returns error message and exits with code 1
- Task already complete: May return warning message

### 4. Incomplete Task Command

**Command**: `incomplete`
**Description**: Marks a task as incomplete
**Usage**: `todo incomplete <task-id>`

#### Parameters
- `task-id` (string, required): The ID of the task to mark as incomplete

#### Examples
```bash
todo incomplete 1
```

#### Expected Output
On success:
```
Task 1 marked as incomplete
```

#### Error Cases
- Invalid task ID: Returns error message and exits with code 1
- Task already incomplete: May return warning message

### 5. Update Task Command

**Command**: `update`
**Description**: Updates the details of an existing task
**Usage**: `todo update <task-id> [--title TITLE] [--description DESCRIPTION]`

#### Parameters
- `task-id` (string, required): The ID of the task to update
- `--title` (string, optional): New title for the task
- `--description` (string, optional): New description for the task

#### Examples
```bash
todo update 1 --title "Buy weekend groceries"
todo update 1 --title "Buy weekend groceries" --description "Milk, bread, eggs, fruits"
```

#### Expected Output
On success:
```
Task 1 updated successfully
```

#### Error Cases
- Invalid task ID: Returns error message and exits with code 1
- Empty title provided: Returns error message and exits with code 1

### 6. Delete Task Command

**Command**: `delete`
**Description**: Removes a task from the todo list
**Usage**: `todo delete <task-id>`

#### Parameters
- `task-id` (string, required): The ID of the task to delete

#### Examples
```bash
todo delete 1
```

#### Expected Output
On success:
```
Task 1 deleted successfully
```

#### Error Cases
- Invalid task ID: Returns error message and exits with code 1

### 7. Help Command

**Command**: `--help` or `-h`
**Description**: Displays help information for the application or specific commands
**Usage**: `todo --help` or `todo <command> --help`

#### Examples
```bash
todo --help
todo add --help
```

#### Expected Output
Displays usage information and available options for the application or specific command.

## Global Options

### Verbose Mode
- `--verbose` or `-v`: Enable verbose output for debugging

### Output Format
- `--format FORMAT`: Specify output format (table, json, csv) where applicable

## Error Handling

### Exit Codes
- `0`: Success
- `1`: General error
- `2`: Command-line usage error
- `3`: Task not found error

### Standard Error Messages
- `Error: Task with ID <id> not found` - When referencing a non-existent task
- `Error: Title cannot be empty` - When providing an empty title
- `Error: Invalid command` - When using an unrecognized command

## Data Formats

### Input Validation
- Task titles: Non-empty strings after whitespace trimming
- Task IDs: Valid UUIDs or numeric identifiers generated by the system
- Descriptions: Optional strings up to 1000 characters

### Output Formatting
- Tabular format for list operations
- JSON format for machine-readable output (when specified)
- Human-readable format for success/error messages