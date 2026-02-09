"""
Unit tests for the TaskService.
"""
import pytest
from src.task_service import TaskService
from src.task import Task, InMemoryTaskStorage
from src.lib.exceptions import InvalidTaskError, TaskNotFoundError


class TestTaskService:
    """Test cases for the TaskService class."""
    
    def setup_method(self):
        """Set up a fresh service for each test."""
        storage = InMemoryTaskStorage()
        self.service = TaskService(storage)
    
    def test_add_task_success(self):
        """Test adding a task successfully."""
        task_id = self.service.add_task("Test Task", "Test Description")
        
        assert task_id == 1
        task = self.service.get_task(task_id)
        assert task is not None
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status is False
    
    def test_add_task_without_description(self):
        """Test adding a task without description."""
        task_id = self.service.add_task("Test Task")
        
        assert task_id == 1
        task = self.service.get_task(task_id)
        assert task is not None
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.status is False
    
    def test_add_task_empty_title_error(self):
        """Test that adding a task with empty title raises an error."""
        with pytest.raises(InvalidTaskError):
            self.service.add_task("")
    
    def test_add_task_whitespace_title_error(self):
        """Test that adding a task with whitespace-only title raises an error."""
        with pytest.raises(InvalidTaskError):
            self.service.add_task("   ")
    
    def test_get_task_exists(self):
        """Test getting an existing task."""
        task_id = self.service.add_task("Test Task")
        
        task = self.service.get_task(task_id)
        
        assert task is not None
        assert task.id == task_id
        assert task.title == "Test Task"
    
    def test_get_task_not_exists(self):
        """Test getting a non-existing task."""
        task = self.service.get_task(999)
        
        assert task is None
    
    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        tasks = self.service.get_all_tasks()
        
        assert len(tasks) == 0
    
    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks when some exist."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        
        tasks = self.service.get_all_tasks()
        
        assert len(tasks) == 2
        titles = {task.title for task in tasks}
        assert titles == {"Task 1", "Task 2"}
    
    def test_mark_complete_existing_task(self):
        """Test marking an existing task as complete."""
        task_id = self.service.add_task("Test Task")
        
        # Initially incomplete
        task = self.service.get_task(task_id)
        assert task.status is False
        
        # Mark complete
        updated_task = self.service.mark_complete(task_id)
        
        assert updated_task.status is True
        # Verify the change persisted
        retrieved_task = self.service.get_task(task_id)
        assert retrieved_task.status is True
    
    def test_mark_complete_nonexistent_task(self):
        """Test marking a non-existent task as complete."""
        with pytest.raises(TaskNotFoundError):
            self.service.mark_complete(999)
    
    def test_mark_incomplete_existing_task(self):
        """Test marking an existing task as incomplete."""
        task_id = self.service.add_task("Test Task")
        # First mark complete
        self.service.mark_complete(task_id)
        
        # Verify it's complete
        task = self.service.get_task(task_id)
        assert task.status is True
        
        # Mark incomplete
        updated_task = self.service.mark_incomplete(task_id)
        
        assert updated_task.status is False
        # Verify the change persisted
        retrieved_task = self.service.get_task(task_id)
        assert retrieved_task.status is False
    
    def test_mark_incomplete_nonexistent_task(self):
        """Test marking a non-existent task as incomplete."""
        with pytest.raises(TaskNotFoundError):
            self.service.mark_incomplete(999)
    
    def test_update_task_title(self):
        """Test updating a task's title."""
        task_id = self.service.add_task("Original Title")
        
        updated_task = self.service.update_task(task_id, title="New Title")
        
        assert updated_task.title == "New Title"
        # Verify the change persisted
        retrieved_task = self.service.get_task(task_id)
        assert retrieved_task.title == "New Title"
    
    def test_update_task_description(self):
        """Test updating a task's description."""
        task_id = self.service.add_task("Test Task", "Original Description")
        
        updated_task = self.service.update_task(task_id, description="New Description")
        
        assert updated_task.description == "New Description"
        # Verify the change persisted
        retrieved_task = self.service.get_task(task_id)
        assert retrieved_task.description == "New Description"
    
    def test_update_task_both_fields(self):
        """Test updating both title and description."""
        task_id = self.service.add_task("Original Title", "Original Description")
        
        updated_task = self.service.update_task(task_id, title="New Title", description="New Description")
        
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        # Verify the changes persisted
        retrieved_task = self.service.get_task(task_id)
        assert retrieved_task.title == "New Title"
        assert retrieved_task.description == "New Description"
    
    def test_update_task_invalid_title(self):
        """Test updating a task with an invalid title."""
        task_id = self.service.add_task("Test Task")
        
        with pytest.raises(InvalidTaskError):
            self.service.update_task(task_id, title="")
    
    def test_update_task_invalid_title_whitespace(self):
        """Test updating a task with a whitespace-only title."""
        task_id = self.service.add_task("Test Task")
        
        with pytest.raises(InvalidTaskError):
            self.service.update_task(task_id, title="   ")
    
    def test_update_nonexistent_task(self):
        """Test updating a non-existent task."""
        with pytest.raises(TaskNotFoundError):
            self.service.update_task(999, title="New Title")
    
    def test_delete_existing_task(self):
        """Test deleting an existing task."""
        task_id = self.service.add_task("Test Task")
        
        # Verify task exists
        assert self.service.get_task(task_id) is not None
        
        # Delete the task
        self.service.delete_task(task_id)
        
        # Verify task no longer exists
        assert self.service.get_task(task_id) is None
    
    def test_delete_nonexistent_task(self):
        """Test deleting a non-existent task."""
        with pytest.raises(TaskNotFoundError):
            self.service.delete_task(999)