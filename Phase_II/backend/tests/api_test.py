import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from src.models.user import User


@pytest.fixture(name="test_user")
def test_user_fixture(session: Session):
    # Create a test user
    user = User(
        username="testuser",
        email="test@example.com",
        hashed_password="hashed_test_password"
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def test_get_tasks_for_user(client: TestClient, test_user: User):
    """Test getting all tasks for a specific user"""
    response = client.get(f"/api/{test_user.id}/tasks")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_create_task_for_user(client: TestClient, test_user: User):
    """Test creating a new task for a specific user"""
    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }
    response = client.post(f"/api/{test_user.id}/tasks", json=task_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"
    assert data["user_id"] == test_user.id
    assert data["completed"] is False


def test_get_specific_task(client: TestClient, test_user: User):
    """Test getting a specific task for a user"""
    # First create a task
    task_data = {
        "title": "Specific Task",
        "description": "Task to retrieve"
    }
    create_response = client.post(f"/api/{test_user.id}/tasks", json=task_data)
    assert create_response.status_code == 200
    created_task = create_response.json()
    task_id = created_task["id"]

    # Then retrieve it
    response = client.get(f"/api/{test_user.id}/tasks/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Specific Task"


def test_update_task(client: TestClient, test_user: User):
    """Test updating an existing task"""
    # First create a task
    task_data = {
        "title": "Original Task",
        "description": "Original Description"
    }
    create_response = client.post(f"/api/{test_user.id}/tasks", json=task_data)
    assert create_response.status_code == 200
    created_task = create_response.json()
    task_id = created_task["id"]

    # Then update it
    update_data = {
        "title": "Updated Task",
        "description": "Updated Description",
        "completed": True
    }
    response = client.put(f"/api/{test_user.id}/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Updated Task"
    assert data["completed"] is True


def test_delete_task(client: TestClient, test_user: User):
    """Test deleting a task"""
    # First create a task
    task_data = {
        "title": "Task to Delete",
        "description": "Will be deleted"
    }
    create_response = client.post(f"/api/{test_user.id}/tasks", json=task_data)
    assert create_response.status_code == 200
    created_task = create_response.json()
    task_id = created_task["id"]

    # Verify it exists
    get_response = client.get(f"/api/{test_user.id}/tasks/{task_id}")
    assert get_response.status_code == 200

    # Then delete it
    delete_response = client.delete(f"/api/{test_user.id}/tasks/{task_id}")
    assert delete_response.status_code == 204

    # Verify it's gone
    get_response_after_delete = client.get(f"/api/{test_user.id}/tasks/{task_id}")
    assert get_response_after_delete.status_code == 404


def test_toggle_task_completion(client: TestClient, test_user: User):
    """Test toggling task completion status"""
    # First create a task
    task_data = {
        "title": "Toggle Completion Task",
        "description": "Task to toggle completion"
    }
    create_response = client.post(f"/api/{test_user.id}/tasks", json=task_data)
    assert create_response.status_code == 200
    created_task = create_response.json()
    task_id = created_task["id"]

    # Initially should be false
    get_response = client.get(f"/api/{test_user.id}/tasks/{task_id}")
    assert get_response.status_code == 200
    assert get_response.json()["completed"] is False

    # Toggle to true
    patch_response = client.patch(f"/api/{test_user.id}/tasks/{task_id}/complete")
    assert patch_response.status_code == 200
    assert patch_response.json()["completed"] is True

    # Toggle back to false
    patch_response = client.patch(f"/api/{test_user.id}/tasks/{task_id}/complete")
    assert patch_response.status_code == 200
    assert patch_response.json()["completed"] is False