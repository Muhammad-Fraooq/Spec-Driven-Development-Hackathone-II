"""
Integration test for viewing tasks functionality.
"""
import pytest
import sys
from io import StringIO
from unittest.mock import patch
from src.main import main
from src.task import InMemoryTaskStorage, Task


class TestViewTasksIntegration:
    """Integration tests for the view tasks functionality."""

    def setup_method(self):
        """Set up a fresh storage for each test."""
        self.storage = InMemoryTaskStorage()

    def test_list_tasks_when_empty(self):
        """Test listing tasks when no tasks exist."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Patch the storage to use our test instance and simulate command: todo list
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage):
                exit_code = main(['list'])

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert exit_code == 0
            assert "No tasks found." in output

        finally:
            sys.stdout = sys.__stdout__

    def test_list_tasks_with_single_task(self):
        """Test listing tasks when one task exists."""
        # Add a task to storage
        task = Task(id=0, title='Test Task', description='Test Description', status=False)
        task_id = self.storage.add_task(task)

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Patch the storage to use our test instance and simulate command: todo list
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage):
                exit_code = main(['list'])

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert exit_code == 0
            assert str(task_id) in output  # Task ID
            assert "Incomplete" in output  # Task status
            assert "Test Task" in output  # Task title
            assert "Test Description" in output  # Task description

        finally:
            sys.stdout = sys.__stdout__

    def test_list_tasks_with_multiple_tasks(self):
        """Test listing tasks when multiple tasks exist."""
        # Add multiple tasks to storage
        task1 = Task(id=0, title='Task 1', description='Description 1', status=False)
        task2 = Task(id=0, title='Task 2', description='Description 2', status=True)

        self.storage.add_task(task1)
        self.storage.add_task(task2)

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Patch the storage to use our test instance and simulate command: todo list
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage):
                exit_code = main(['list'])

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert exit_code == 0
            assert "1" in output  # Task ID 1
            assert "2" in output  # Task ID 2
            assert "Incomplete" in output  # Task 1 status
            assert "Complete" in output  # Task 2 status
            assert "Task 1" in output  # Task 1 title
            assert "Task 2" in output  # Task 2 title
            assert "Description 1" in output  # Task 1 description
            assert "Description 2" in output  # Task 2 description

        finally:
            sys.stdout = sys.__stdout__