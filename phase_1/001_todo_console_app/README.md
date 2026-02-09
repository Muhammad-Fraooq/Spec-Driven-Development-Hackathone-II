# Todo Console Application

A command-line todo application that allows you to manage your tasks from the terminal. The application provides functionality to add, delete, update, view, and mark tasks as complete/incomplete.

## Features

- **Add tasks**: Add new tasks with a title and optional description
- **List tasks**: View all tasks with their status indicators
- **Mark tasks**: Update task status to complete or incomplete
- **Update tasks**: Modify existing task details (title and/or description)
- **Delete tasks**: Remove tasks from your list
- **Persistent storage**: Tasks are saved to a JSON file and persist between sessions
- **Error handling**: Clear error messages for invalid operations

## Installation

This application is written in Python 3.13+ and requires no additional dependencies beyond the standard library.

1. Clone or download the repository
2. Navigate to the project directory
3. Run the application using Python

## Usage

### Add a new task
```bash
python -m src.main add --title "Task title" --description "Task description (optional)"
```

Or using the installed script:
```bash
todo add --title "Task title" --description "Task description (optional)"
```

### List all tasks
```bash
python -m src.main list
```

Or:
```bash
todo list
```

### Mark a task as complete
```bash
python -m src.main complete --id 1
```

Or:
```bash
todo complete --id 1
```

### Mark a task as incomplete
```bash
python -m src.main incomplete --id 1
```

Or:
```bash
todo incomplete --id 1
```

### Update a task
```bash
python -m src.main update --id 1 --title "New title" --description "New description"
```

Or:
```bash
todo update --id 1 --title "New title" --description "New description"
```

### Delete a task
```bash
python -m src.main delete --id 1
```

Or:
```bash
todo delete --id 1
```

### Show help
```bash
python -m src.main --help
```

Or:
```bash
todo --help
```

## Example Workflow

1. Add a task:
   ```bash
   todo add --title "Learn Python" --description "Complete Python tutorial"
   ```

2. List all tasks:
   ```bash
   todo list
   ```

3. Mark task as complete:
   ```bash
   todo complete --id 1
   ```

4. Update task details:
   ```bash
   todo update --id 1 --title "Master Python"
   ```

5. Delete task:
   ```bash
   todo delete --id 1
   ```

## Running Tests

To run the unit tests:
```bash
python -m pytest tests/unit
```

To run the integration tests:
```bash
python -m pytest tests/integration
```

To run all tests:
```bash
python -m pytest tests/
```

## Task Status

Tasks can have one of two statuses:
- **Incomplete**: The default status for new tasks
- **Complete**: Tasks that have been marked as completed

## Storage

Tasks are stored in a JSON file named `tasks.json` in the application directory. This allows tasks to persist between application runs.

## Error Handling

The application provides clear error messages for:
- Attempting to add a task with an empty or whitespace-only title
- Attempting to update, delete, or mark a non-existent task
- Other invalid operations

## Architecture

The application follows a clean architecture pattern with separation of concerns:

- **Models**: Task entity definition
- **Services**: Business logic for task operations
- **Storage**: Persistence layer (both in-memory and file-based)
- **CLI Interface**: Command-line interface using argparse

## Development

### Running Tests

To run the unit tests:

```bash
python -m pytest tests/unit/
```

To run the integration tests:

```bash
python -m pytest tests/integration/
```

To run all tests:

```bash
python -m pytest tests/
```

### Project Structure

```
├── src/
│   ├── main.py           # CLI entry point
│   ├── task.py           # Task model and in-memory storage
│   ├── persistent_storage.py  # File-based storage
│   ├── task_service.py   # Business logic layer
│   └── lib/
│       └── exceptions.py # Custom exceptions
├── tests/
│   ├── unit/             # Unit tests
│   └── integration/      # Integration tests
├── tasks.json            # Persistent storage file (generated at runtime)
└── README.md
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is open source and available under the MIT License.