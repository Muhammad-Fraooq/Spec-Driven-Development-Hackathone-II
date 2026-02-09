"""
Task service containing business logic for task operations.
"""
from typing import List, Optional
from .task import Task, InMemoryTaskStorage
from .lib.exceptions import InvalidTaskError, TaskNotFoundError


class TaskService:
    """
    Service layer for task operations implementing the business logic.
    """
    def __init__(self, storage: InMemoryTaskStorage = None):
        self.storage = storage or InMemoryTaskStorage()

    def add_task(self, title: str, description: str = "") -> int:
        """
        Add a new task with the given title and optional description.
        Returns the ID of the newly created task.
        """
        task = Task(id=0, title=title.strip(), description=description.strip())
        return self.storage.add_task(task)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        """
        return self.storage.get_task(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        """
        return self.storage.get_all_tasks()

    def mark_complete(self, task_id: int) -> Task:
        """
        Mark a task as complete.
        """
        task = self.storage.get_task(task_id)
        if not task:
            raise TaskNotFoundError(task_id)

        return self.storage.update_task(task_id, status=True)

    def mark_incomplete(self, task_id: int) -> Task:
        """
        Mark a task as incomplete.
        """
        task = self.storage.get_task(task_id)
        if not task:
            raise TaskNotFoundError(task_id)

        return self.storage.update_task(task_id, status=False)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """
        Update task details (title and/or description).
        """
        # Validate title if provided
        if title is not None and not title.strip():
            raise InvalidTaskError("Task title cannot be empty or whitespace-only")

        try:
            return self.storage.update_task(task_id,
                                          title=title.strip() if title else None,
                                          description=description.strip() if description else None)
        except KeyError:
            raise TaskNotFoundError(task_id)

    def delete_task(self, task_id: int):
        """
        Delete a task by its ID.
        """
        try:
            self.storage.delete_task(task_id)
        except KeyError:
            raise TaskNotFoundError(task_id)