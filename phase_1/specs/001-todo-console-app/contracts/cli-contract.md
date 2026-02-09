# CLI Contract: Todo Console Application

**Feature**: Todo In-Memory Python Console App
**Date**: 2026-02-05
**Branch**: 001-todo-console-app

## Command Structure

The application follows the pattern: `python -m src.cli.main <command> [options]`

## Commands

### `add`
Adds a new task to the todo list.

#### Arguments
- `--title` (required): Title of the task (string)
- `--description` (optional): Description of the task (string)

#### Response
- Success: Prints "Task added successfully with ID: <id>"
- Error: Prints error message to stderr

#### Validation
- Title must not be empty or whitespace-only
- If validation fails, prints error message and exits with code 1

### `list`
Displays all tasks with their status indicators.

#### Arguments
- None

#### Response
- Success: Prints formatted list of all tasks with ID, title, description, and status
- If no tasks exist: Prints "No tasks found."

### `complete`
Marks a task as complete.

#### Arguments
- `--id` (required): ID of the task to mark complete (integer)

#### Response
- Success: Prints "Task <id> marked as complete"
- Error: Prints error message to stderr

#### Validation
- Task with given ID must exist
- If validation fails, prints error message and exits with code 1

### `incomplete`
Marks a task as incomplete.

#### Arguments
- `--id` (required): ID of the task to mark incomplete (integer)

#### Response
- Success: Prints "Task <id> marked as incomplete"
- Error: Prints error message to stderr

#### Validation
- Task with given ID must exist
- If validation fails, prints error message and exits with code 1

### `update`
Updates task details.

#### Arguments
- `--id` (required): ID of the task to update (integer)
- `--title` (optional): New title for the task (string)
- `--description` (optional): New description for the task (string)

#### Response
- Success: Prints "Task <id> updated successfully"
- Error: Prints error message to stderr

#### Validation
- Task with given ID must exist
- If title is provided, it must not be empty or whitespace-only
- If validation fails, prints error message and exits with code 1

### `delete`
Deletes a task.

#### Arguments
- `--id` (required): ID of the task to delete (integer)

#### Response
- Success: Prints "Task <id> deleted successfully"
- Error: Prints error message to stderr

#### Validation
- Task with given ID must exist
- If validation fails, prints error message and exits with code 1

### `--help`
Displays help information.

#### Arguments
- None

#### Response
- Prints help text showing all available commands and options