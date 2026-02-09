"""
Integration test for updating tasks functionality.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.main import main
from src.task import InMemoryTaskStorage, Task


class TestUpdateTaskIntegration:
    """Integration tests for the update task functionality."""

    def setup_method(self):
        """Set up a fresh storage for each test."""
        self.storage = InMemoryTaskStorage()
    
    def test_update_task_title_and_description(self):
        """Test updating a task's title and description."""
        # Add a task to storage
        task = Task(id=0, title='Original Title', description='Original Description', status=False)
        task_id = self.storage.add_task(task)

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Patch the storage to use our test instance and simulate command: todo update --id 1 --title "New Title" --description "New Description"
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage):
                exit_code = main(['update', '--id', str(task_id), '--title', 'New Title', '--description', 'New Description'])

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert exit_code == 0
            assert f"Task {task_id} updated successfully" in output

            # Verify the task was updated in storage
            updated_task = self.storage.get_task(task_id)
            assert updated_task.title == "New Title"
            assert updated_task.description == "New Description"
            assert updated_task.status is False  # Status should remain unchanged

        finally:
            sys.stdout = sys.__stdout__

    def test_update_task_title_only(self):
        """Test updating a task's title only."""
        # Add a task to storage
        task = Task(id=0, title='Original Title', description='Original Description', status=True)
        task_id = self.storage.add_task(task)

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Patch the storage to use our test instance and simulate command: todo update --id 1 --title "New Title"
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage):
                exit_code = main(['update', '--id', str(task_id), '--title', 'New Title'])

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert exit_code == 0
            assert f"Task {task_id} updated successfully" in output

            # Verify the task was updated in storage
            updated_task = self.storage.get_task(task_id)
            assert updated_task.title == "New Title"
            assert updated_task.description == "Original Description"  # Should remain unchanged
            assert updated_task.status is True  # Status should remain unchanged

        finally:
            sys.stdout = sys.__stdout__

    def test_update_task_description_only(self):
        """Test updating a task's description only."""
        # Add a task to storage
        task = Task(id=0, title='Original Title', description='Original Description', status=False)
        task_id = self.storage.add_task(task)

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Patch the storage to use our test instance and simulate command: todo update --id 1 --description "New Description"
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage):
                exit_code = main(['update', '--id', str(task_id), '--description', 'New Description'])

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert exit_code == 0
            assert f"Task {task_id} updated successfully" in output

            # Verify the task was updated in storage
            updated_task = self.storage.get_task(task_id)
            assert updated_task.title == "Original Title"  # Should remain unchanged
            assert updated_task.description == "New Description"
            assert updated_task.status is False  # Status should remain unchanged

        finally:
            sys.stdout = sys.__stdout__

    def test_update_nonexistent_task_error(self):
        """Test updating a non-existent task shows error."""
        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            # Patch the storage to use our test instance, sys.exit to prevent actual exit, and simulate command: todo update --id 999 --title "New Title"
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage), \
                 patch('sys.exit') as mock_exit:
                main(['update', '--id', '999', '--title', 'New Title'])
                
                # Verify that sys.exit(1) was called
                mock_exit.assert_called_once_with(1)

            # Restore stderr
            sys.stderr = sys.__stderr__

            output = captured_output.getvalue()

            # Verify the error output
            assert "Error:" in output
            assert "not found" in output

        finally:
            sys.stderr = sys.__stderr__

    def test_update_task_with_empty_title_error(self):
        """Test updating a task with an empty title shows error."""
        # Add a task to storage
        task = Task(id=0, title='Original Title', description='Original Description', status=False)
        task_id = self.storage.add_task(task)

        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            # Patch the storage to use our test instance, sys.exit to prevent actual exit, and simulate command: todo update --id 1 --title ""
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage), \
                 patch('sys.exit') as mock_exit:
                main(['update', '--id', str(task_id), '--title', ''])
                
                # Verify that sys.exit(1) was called
                mock_exit.assert_called_once_with(1)

            # Restore stderr
            sys.stderr = sys.__stderr__

            output = captured_output.getvalue()

            # Verify the error output
            assert "Error:" in output
            assert "Task title cannot be empty or whitespace-only" in output

            # Verify the task was not updated in storage
            original_task = self.storage.get_task(task_id)
            assert original_task.title == "Original Title"

        finally:
            sys.stderr = sys.__stderr__

    def test_update_task_with_whitespace_title_error(self):
        """Test updating a task with a whitespace-only title shows error."""
        # Add a task to storage
        task = Task(id=0, title='Original Title', description='Original Description', status=False)
        task_id = self.storage.add_task(task)

        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            # Patch the storage to use our test instance, sys.exit to prevent actual exit, and simulate command: todo update --id 1 --title "   "
            with patch('src.main.InMemoryTaskStorage', return_value=self.storage), \
                 patch('sys.exit') as mock_exit:
                main(['update', '--id', str(task_id), '--title', '   '])
                
                # Verify that sys.exit(1) was called
                mock_exit.assert_called_once_with(1)

            # Restore stderr
            sys.stderr = sys.__stderr__

            output = captured_output.getvalue()

            # Verify the error output
            assert "Error:" in output
            assert "Task title cannot be empty or whitespace-only" in output

            # Verify the task was not updated in storage
            original_task = self.storage.get_task(task_id)
            assert original_task.title == "Original Title"

        finally:
            sys.stderr = sys.__stderr__