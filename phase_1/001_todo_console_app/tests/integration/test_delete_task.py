"""
Integration test for deleting tasks functionality.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.main import main
from src.task import InMemoryTaskStorage, Task


class TestDeleteTaskIntegration:
    """Integration tests for the delete task functionality."""

    def setup_method(self):
        """Set up a fresh storage for each test."""
        from src.task import InMemoryTaskStorage
        self.storage = InMemoryTaskStorage()

    def test_delete_existing_task(self):
        """Test deleting an existing task."""
        # Add a task to storage
        task = Task(id=0, title='Task to Delete', description='Description', status=False)
        task_id = self.storage.add_task(task)

        # Verify task exists
        assert self.storage.get_task(task_id) is not None

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Call main with our test storage instance and simulate command: todo delete --id 1
            with patch('sys.exit') as mock_exit:
                main(['delete', '--id', str(task_id)], storage=self.storage)
                
                # Verify that sys.exit was not called on success
                mock_exit.assert_not_called()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert f"Task {task_id} deleted successfully" in output

            # Verify the task was deleted from storage
            assert self.storage.get_task(task_id) is None

        finally:
            sys.stdout = sys.__stdout__

    def test_delete_nonexistent_task_error(self):
        """Test deleting a non-existent task shows error."""
        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            # Call main with our test storage instance, sys.exit to prevent actual exit, and simulate command: todo delete --id 999
            with patch('sys.exit') as mock_exit:
                main(['delete', '--id', '999'], storage=self.storage)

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