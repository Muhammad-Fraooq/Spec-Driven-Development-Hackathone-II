"""
Persistent file-based storage for tasks using JSON.
"""
import json
import os
from typing import Optional, Dict, Any
from .task import Task


class FileTaskStorage:
    """
    File-based storage for tasks using JSON serialization.
    """
    def __init__(self, file_path: str = "tasks.json"):
        self.file_path = file_path
        self._tasks = {}
        self._next_id = 1
        self._load_from_file()

    def _load_from_file(self):
        """Load tasks from the JSON file."""
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    loaded_tasks = {}
                    for k, v in data.get('tasks', {}).items():
                        task = Task(id=v['id'], title=v['title'], description=v['description'], status=v['status'])
                        loaded_tasks[int(k)] = task
                    self._tasks = loaded_tasks
                    self._next_id = data.get('next_id', 1)
            except (json.JSONDecodeError, KeyError, TypeError, AttributeError):
                # If there's an error loading the file, start fresh
                self._tasks = {}
                self._next_id = 1
        else:
            self._tasks = {}
            self._next_id = 1

    def _save_to_file(self):
        """Save tasks to the JSON file."""
        # Convert tasks to serializable format
        serializable_tasks = {}
        for task_id, task in self._tasks.items():
            serializable_tasks[task_id] = {
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'status': task.status
            }
        
        data = {
            'tasks': serializable_tasks,
            'next_id': self._next_id
        }
        
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def add_task(self, task: Task) -> int:
        """Add a task and return its ID."""
        task.id = self._next_id
        self._tasks[self._next_id] = task
        self._next_id += 1
        self._save_to_file()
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

        self._save_to_file()
        return task

    def delete_task(self, task_id: int):
        """Delete a task by ID."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        del self._tasks[task_id]
        self._save_to_file()

    def clear(self):
        """Clear all tasks (useful for testing)."""
        self._tasks = {}
        self._next_id = 1
        self._save_to_file()