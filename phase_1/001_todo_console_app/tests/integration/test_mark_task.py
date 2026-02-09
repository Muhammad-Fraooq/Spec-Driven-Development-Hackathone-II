"""
Integration test for marking tasks complete/incomplete functionality.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.main import main
from src.task import InMemoryTaskStorage, Task


class TestMarkTaskIntegration:
    """Integration tests for the mark task functionality."""

    def setup_method(self):
        """Set up a fresh storage for each test."""
        from src.task import InMemoryTaskStorage
        self.storage = InMemoryTaskStorage()

    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        # Add a task to storage
        task = Task(id=0, title='Test Task', description='Test Description', status=False)
        task_id = self.storage.add_task(task)

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Call main with our test storage instance and simulate command: todo complete --id 1
            with patch('sys.exit') as mock_exit:
                main(['complete', '--id', str(task_id)], storage=self.storage)
                
                # Verify that sys.exit was not called on success
                mock_exit.assert_not_called()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert f"Task {task_id} marked as complete" in output

            # Verify the task status was updated in storage
            updated_task = self.storage.get_task(task_id)
            assert updated_task.status is True
            assert updated_task.status_str == "Complete"

        finally:
            sys.stdout = sys.__stdout__

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        # Add a task to storage and mark it complete first
        task = Task(id=0, title='Test Task', description='Test Description', status=True)
        task_id = self.storage.add_task(task)

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            # Call main with our test storage instance and simulate command: todo incomplete --id 1
            with patch('sys.exit') as mock_exit:
                main(['incomplete', '--id', str(task_id)], storage=self.storage)
                
                # Verify that sys.exit was not called on success
                mock_exit.assert_not_called()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Verify the output
            assert f"Task {task_id} marked as incomplete" in output

            # Verify the task status was updated in storage
            updated_task = self.storage.get_task(task_id)
            assert updated_task.status is False
            assert updated_task.status_str == "Incomplete"

        finally:
            sys.stdout = sys.__stdout__

    def test_mark_nonexistent_task_complete_error(self):
        """Test marking a non-existent task as complete shows error."""
        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            # Call main with our test storage instance, sys.exit to prevent actual exit, and simulate command: todo complete --id 999
            with patch('sys.exit') as mock_exit:
                main(['complete', '--id', '999'], storage=self.storage)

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

    def test_mark_nonexistent_task_incomplete_error(self):
        """Test marking a non-existent task as incomplete shows error."""
        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output

        try:
            # Call main with our test storage instance, sys.exit to prevent actual exit, and simulate command: todo incomplete --id 999
            with patch('sys.exit') as mock_exit:
                main(['incomplete', '--id', '999'], storage=self.storage)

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