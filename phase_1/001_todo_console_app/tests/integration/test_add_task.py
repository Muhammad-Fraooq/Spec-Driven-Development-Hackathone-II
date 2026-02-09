"""
Integration test for adding tasks functionality.
"""
import pytest
import sys
from io import StringIO
from unittest.mock import patch
from src.main import main
from src.task import InMemoryTaskStorage


class TestAddTaskIntegration:
    """Integration tests for the add task functionality."""

    def setup_method(self):
        """Set up a fresh storage for each test."""
        from src.task import InMemoryTaskStorage
        self.storage = InMemoryTaskStorage()
    
    def test_add_task_success(self):
        """Test adding a task successfully through CLI."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Call main with our test storage instance and simulate command: todo add --title "Test Task" --description "Test Description"
            with patch('sys.exit') as mock_exit:
                main(['add', '--title', 'Test Task', '--description', 'Test Description'], storage=self.storage)
                
                # Verify that sys.exit was not called on success
                mock_exit.assert_not_called()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert "Task added successfully with ID:" in output

            # Verify the task was actually added to storage
            tasks = self.storage.get_all_tasks()
            assert len(tasks) == 1
            task = tasks[0]
            assert task.title == "Test Task"
            assert task.description == "Test Description"
            assert task.status is False  # Should be incomplete by default

        finally:
            sys.stdout = sys.__stdout__
    
    def test_add_task_without_description(self):
        """Test adding a task without description through CLI."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Call main with our test storage instance and simulate command: todo add --title "Test Task"
            with patch('sys.exit') as mock_exit:
                main(['add', '--title', 'Test Task'], storage=self.storage)
                
                # Verify that sys.exit was not called on success
                mock_exit.assert_not_called()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert "Task added successfully with ID:" in output

            # Verify the task was actually added to storage
            tasks = self.storage.get_all_tasks()
            assert len(tasks) == 1
            task = tasks[0]
            assert task.title == "Test Task"
            assert task.description == ""  # Should be empty string
            assert task.status is False  # Should be incomplete by default

        finally:
            sys.stdout = sys.__stdout__

    def test_add_task_empty_title_error(self):
        """Test that adding a task with empty title shows error."""
        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            # Call main with our test storage instance, sys.exit to prevent actual exit, and simulate command: todo add --title "" --description "Test Description"
            with patch('sys.exit') as mock_exit:
                main(['add', '--title', '', '--description', 'Test Description'], storage=self.storage)
                
                # Verify that sys.exit(1) was called
                mock_exit.assert_called_once_with(1)

            # Restore stderr
            sys.stderr = sys.__stderr__

            output = captured_output.getvalue()

            # Verify the error output
            assert "Error:" in output
            assert "Task title cannot be empty or whitespace-only" in output

            # Verify no task was added to storage
            tasks = self.storage.get_all_tasks()
            assert len(tasks) == 0

        finally:
            sys.stderr = sys.__stderr__

    def test_add_task_whitespace_title_error(self):
        """Test that adding a task with whitespace-only title shows error."""
        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            # Call main with our test storage instance, sys.exit to prevent actual exit, and simulate command: todo add --title "   " --description "Test Description"
            with patch('sys.exit') as mock_exit:
                main(['add', '--title', '   ', '--description', 'Test Description'], storage=self.storage)
                
                # Verify that sys.exit(1) was called
                mock_exit.assert_called_once_with(1)

            # Restore stderr
            sys.stderr = sys.__stderr__

            output = captured_output.getvalue()

            # Verify the error output
            assert "Error:" in output
            assert "Task title cannot be empty or whitespace-only" in output

            # Verify no task was added to storage
            tasks = self.storage.get_all_tasks()
            assert len(tasks) == 0

        finally:
            sys.stderr = sys.__stderr__