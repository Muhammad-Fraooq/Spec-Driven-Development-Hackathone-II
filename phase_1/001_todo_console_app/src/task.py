"""
Task model representing a single todo item.
"""
from dataclasses import dataclass
from typing import Optional
from .lib.exceptions import InvalidTaskError


@dataclass
class Task:
    """
    Represents a single todo item with properties:
    ID (unique identifier), Title (required string),
    Description (optional string), Status (Complete/Incomplete boolean)
    """
    id: int
    title: str
    description: Optional[str] = ""
    status: bool = False  # False = Incomplete, True = Complete

    def __post_init__(self):
        """Validate that title is not empty or whitespace-only."""
        if not self.title.strip():
            raise InvalidTaskError("Task title cannot be empty or whitespace-only")

    @property
    def status_str(self) -> str:
        """Return string representation of status."""
        return "Complete" if self.status else "Incomplete"


class InMemoryTaskStorage:
    """
    In-memory storage for tasks using a dictionary.
    """
    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def add_task(self, task: Task) -> int:
        """Add a task and return its ID."""
        task.id = self._next_id
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task.id

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID."""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list:
        """Get all tasks."""
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: str = None, description: str = None, status: bool = None):
        """Update a task's details."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            task.status = status

        return task

    def delete_task(self, task_id: int):
        """Delete a task by ID."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        del self._tasks[task_id]

    def clear(self):
        """Clear all tasks (useful for testing)."""
        self._tasks.clear()
        self._next_id = 1