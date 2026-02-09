# Quickstart Guide: Todo Console Application

**Feature**: Todo Console Application
**Date**: 2026-02-05
**Author**: Spec-Kit Plus

## Overview

This guide provides a quick introduction to setting up and using the Todo Console Application. It covers installation, basic usage, and common operations.

## Prerequisites

- Python 3.13 or higher
- UV package manager (recommended) or pip
- Command-line interface (Terminal on macOS/Linux, Command Prompt or PowerShell on Windows)

## Installation

### Using UV (Recommended)

```bash
# Clone or download the project
git clone <repository-url>
cd todo-console-app

# Create virtual environment using UV
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt
```

### Using Pip

```bash
# Clone or download the project
git clone <repository-url>
cd todo-console-app

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Basic Usage

### Running the Application

```bash
# From the project root directory
python -m src.cli.main --help

# Or if installed as a package
todo --help
```

### Available Commands

#### Add a Task
```bash
python -m src.cli.main add "Task title" --description "Optional description"
```

#### List All Tasks
```bash
python -m src.cli.main list
```

#### Mark Task as Complete
```bash
python -m src.cli.main complete <task-id>
```

#### Mark Task as Incomplete
```bash
python -m src.cli.main incomplete <task-id>
```

#### Update a Task
```bash
python -m src.cli.main update <task-id> --title "New title" --description "New description"
```

#### Delete a Task
```bash
python -m src.cli.main delete <task-id>
```

## Example Workflow

### 1. Add Tasks
```bash
python -m src.cli.main add "Buy groceries" --description "Milk, bread, eggs"
python -m src.cli.main add "Finish report" --description "Complete quarterly report"
```

### 2. View All Tasks
```bash
python -m src.cli.main list
```

### 3. Mark a Task as Complete
```bash
# First, list tasks to see their IDs
python -m src.cli.main list
# Then mark the first task as complete (assuming its ID is 1)
python -m src.cli.main complete 1
```

### 4. Update a Task
```bash
python -m src.cli.main update 2 --title "Finished report" --description "Submitted quarterly report"
```

### 5. Delete a Task
```bash
python -m src.cli.main delete 2
```

## Common Options

- `--help`: Show help information for any command
- `--verbose`: Enable verbose output for debugging
- `--format`: Specify output format (table, json, csv)

## Troubleshooting

### Common Issues

1. **Command not found**
   - Ensure you're running from the project root
   - Verify virtual environment is activated
   - Check that dependencies are installed

2. **Permission errors**
   - Ensure you have write permissions in the project directory
   - On some systems, you may need to run with appropriate permissions

3. **Invalid task ID**
   - Use `list` command to see valid task IDs
   - Task IDs are assigned automatically when tasks are created

## Development Setup

For developers contributing to the project:

```bash
# Install in development mode
pip install -e .

# Run tests
pytest

# Run specific test file
pytest tests/unit/test_task_model.py
```

## Next Steps

- Explore the API contracts in the `contracts/` directory
- Review the detailed data model in `data-model.md`
- Check the comprehensive test suite in the `tests/` directory