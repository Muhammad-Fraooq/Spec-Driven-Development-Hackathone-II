"""
Unit tests for the Task model.
"""
import pytest
from src.task import Task, InMemoryTaskStorage
from src.lib.exceptions import InvalidTaskError


class TestTask:
    """Test cases for the Task dataclass."""
    
    def test_task_creation_valid(self):
        """Test creating a valid task."""
        task = Task(id=1, title="Test Task", description="Test Description", status=False)
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status is False
    
    def test_task_defaults(self):
        """Test task creation with default values."""
        task = Task(id=1, title="Test Task")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.status is False
    
    def test_task_status_str_property(self):
        """Test the status_str property."""
        task_complete = Task(id=1, title="Test", status=True)
        task_incomplete = Task(id=2, title="Test", status=False)
        
        assert task_complete.status_str == "Complete"
        assert task_incomplete.status_str == "Incomplete"
    
    def test_empty_title_validation(self):
        """Test that creating a task with an empty title raises an error."""
        with pytest.raises(InvalidTaskError):
            Task(id=1, title="", description="Test")
    
    def test_whitespace_only_title_validation(self):
        """Test that creating a task with a whitespace-only title raises an error."""
        with pytest.raises(InvalidTaskError):
            Task(id=1, title="   ", description="Test")


class TestInMemoryTaskStorage:
    """Test cases for the InMemoryTaskStorage class."""
    
    def test_initial_state(self):
        """Test initial state of storage."""
        storage = InMemoryTaskStorage()
        assert len(storage.get_all_tasks()) == 0
    
    def test_add_task(self):
        """Test adding a task."""
        storage = InMemoryTaskStorage()
        task = Task(id=0, title="Test Task")
        
        task_id = storage.add_task(task)
        
        assert task_id == 1  # First task should get ID 1
        assert task.id == 1  # Task ID should be updated
    
    def test_get_task(self):
        """Test retrieving a task by ID."""
        storage = InMemoryTaskStorage()
        task = Task(id=0, title="Test Task")
        task_id = storage.add_task(task)
        
        retrieved_task = storage.get_task(task_id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == task_id
        assert retrieved_task.title == "Test Task"
    
    def test_get_nonexistent_task(self):
        """Test retrieving a non-existent task."""
        storage = InMemoryTaskStorage()
        
        retrieved_task = storage.get_task(999)
        
        assert retrieved_task is None
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        storage = InMemoryTaskStorage()
        task1 = Task(id=0, title="Task 1")
        task2 = Task(id=0, title="Task 2")
        
        storage.add_task(task1)
        storage.add_task(task2)
        
        all_tasks = storage.get_all_tasks()
        
        assert len(all_tasks) == 2
        titles = {task.title for task in all_tasks}
        assert titles == {"Task 1", "Task 2"}
    
    def test_update_task(self):
        """Test updating a task."""
        storage = InMemoryTaskStorage()
        task = Task(id=0, title="Original Task")
        task_id = storage.add_task(task)
        
        updated_task = storage.update_task(task_id, title="Updated Task", status=True)
        
        assert updated_task.title == "Updated Task"
        assert updated_task.status is True
    
    def test_update_nonexistent_task(self):
        """Test updating a non-existent task."""
        storage = InMemoryTaskStorage()
        
        with pytest.raises(KeyError):
            storage.update_task(999, title="Updated Task")
    
    def test_delete_task(self):
        """Test deleting a task."""
        storage = InMemoryTaskStorage()
        task = Task(id=0, title="Task to Delete")
        task_id = storage.add_task(task)
        
        # Verify task exists
        assert storage.get_task(task_id) is not None
        
        # Delete the task
        storage.delete_task(task_id)
        
        # Verify task no longer exists
        assert storage.get_task(task_id) is None
    
    def test_delete_nonexistent_task(self):
        """Test deleting a non-existent task."""
        storage = InMemoryTaskStorage()
        
        with pytest.raises(KeyError):
            storage.delete_task(999)
    
    def test_clear_storage(self):
        """Test clearing all tasks."""
        storage = InMemoryTaskStorage()
        task1 = Task(id=0, title="Task 1")
        task2 = Task(id=0, title="Task 2")
        
        storage.add_task(task1)
        storage.add_task(task2)
        
        assert len(storage.get_all_tasks()) == 2
        
        storage.clear()
        
        assert len(storage.get_all_tasks()) == 0
        # Verify ID counter resets
        new_task = Task(id=0, title="New Task")
        new_id = storage.add_task(new_task)
        assert new_id == 1