import pytest
from backend.src.dependencies.untils import get_password_hash
from fastapi.testclient import TestClient
from sqlmodel import Session

from src.models.user import User

# The 'session' and 'client' fixtures will be provided by conftest.py


# Fixture for authenticated user and token
@pytest.fixture(name="authenticated_user_and_token")
def authenticated_user_and_token_fixture(client: TestClient, session: Session):
    # Register a user
    email = "auth_task_user@example.com"
    password = "test"  # Changed password
    user = User(email=email, password_hash=get_password_hash(password))
    session.add(user)
    session.commit()
    session.refresh(user)

    # Get token for this user
    response = client.post(
        "/auth/register",  # Use the register endpoint
        json={"email": email, "password": password},
    )
    assert response.status_code == 201  # Ensure registration is successful

    response = client.post("/auth/token", json={"email": email, "password": password})
    token = response.json()["access_token"]
    return {"user": user, "token": token}


# Fixture for a second authenticated user and token (for cross-user access tests)
@pytest.fixture(name="other_user_and_token")
def other_user_and_token_fixture(client: TestClient, session: Session):
    email = "other_user@example.com"
    password = "test"  # Changed password
    user = User(email=email, password_hash=get_password_hash(password))
    session.add(user)
    session.commit()
    session.refresh(user)

    response = client.post(
        "/auth/register",  # Use the register endpoint
        json={"email": email, "password": password},
    )
    assert response.status_code == 201  # Ensure registration is successful

    response = client.post("/auth/token", json={"email": email, "password": password})
    token = response.json()["access_token"]
    return {"user": user, "token": token}


def test_create_task_success(client: TestClient, authenticated_user_and_token: dict):
    user = authenticated_user_and_token["user"]
    token = authenticated_user_and_token["token"]

    response = client.post(
        "/tasks/",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "My First Task", "description": "Details for first task"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "My First Task"
    assert data["owner_id"] == user.id
    assert "id" in data


def test_create_task_unauthorized(client: TestClient):
    response = client.post("/tasks/", json={"title": "Unauthorized Task"})
    assert response.status_code == 401
    assert "Not authenticated" in response.json()["detail"]  # FastAPI's default for missing auth


def test_read_user_tasks_success(client: TestClient, authenticated_user_and_token: dict):
    user = authenticated_user_and_token["user"]
    token = authenticated_user_and_token["token"]

    # Create a task first
    client.post("/tasks/", headers={"Authorization": f"Bearer {token}"}, json={"title": "Task to Read"})

    response = client.get("/tasks/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert any(task["title"] == "Task to Read" for task in data)


def test_read_user_task_success(client: TestClient, authenticated_user_and_token: dict):
    user = authenticated_user_and_token["user"]
    token = authenticated_user_and_token["token"]

    # Create a task
    create_response = client.post(
        "/tasks/",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "Specific Task", "description": "Specific Task Details"},
    )
    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Specific Task"
    assert data["owner_id"] == user.id


def test_read_user_task_not_found(client: TestClient, authenticated_user_and_token: dict):
    token = authenticated_user_and_token["token"]
    response = client.get(
        "/tasks/999",  # Non-existent ID
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 404
    assert "Task not found" in response.json()["detail"]


def test_read_user_task_cross_user_access(
    client: TestClient, authenticated_user_and_token: dict, other_user_and_token: dict
):
    token1 = authenticated_user_and_token["token"]
    token2 = other_user_and_token["token"]

    # User 1 creates a task
    create_response = client.post(
        "/tasks/", headers={"Authorization": f"Bearer {token1}"}, json={"title": "User1's Private Task"}
    )
    task_id_user1 = create_response.json()["id"]

    # User 2 tries to read User 1's task
    response = client.get(f"/tasks/{task_id_user1}", headers={"Authorization": f"Bearer {token2}"})
    assert response.status_code == 404
    assert "Task not found or you don't have permission" in response.json()["detail"]


def test_update_user_task_success(client: TestClient, authenticated_user_and_token: dict):
    user = authenticated_user_and_token["user"]
    token = authenticated_user_and_token["token"]

    # Create a task
    create_response = client.post(
        "/tasks/", headers={"Authorization": f"Bearer {token}"}, json={"title": "Task to Update", "completed": False}
    )
    task_id = create_response.json()["id"]

    # Update the task
    update_data = {"title": "Updated Title", "completed": True}
    response = client.put(f"/tasks/{task_id}", headers={"Authorization": f"Bearer {token}"}, json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Updated Title"
    assert data["completed"] is True


def test_update_user_task_cross_user_access(
    client: TestClient, authenticated_user_and_token: dict, other_user_and_token: dict
):
    token1 = authenticated_user_and_token["token"]
    token2 = other_user_and_token["token"]

    # User 1 creates a task
    create_response = client.post(
        "/tasks/", headers={"Authorization": f"Bearer {token1}"}, json={"title": "User1's task to be updated"}
    )
    task_id_user1 = create_response.json()["id"]

    # User 2 tries to update User 1's task
    update_data = {"title": "Malicious Update"}
    response = client.put(f"/tasks/{task_id_user1}", headers={"Authorization": f"Bearer {token2}"}, json=update_data)
    assert response.status_code == 404
    assert "Task not found or you don't have permission" in response.json()["detail"]


def test_delete_user_task_success(client: TestClient, authenticated_user_and_token: dict):
    user = authenticated_user_and_token["user"]
    token = authenticated_user_and_token["token"]

    # Create a task
    create_response = client.post(
        "/tasks/", headers={"Authorization": f"Bearer {token}"}, json={"title": "Task to Delete"}
    )
    task_id = create_response.json()["id"]

    # Delete the task
    response = client.delete(f"/tasks/{task_id}", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 204  # No Content

    # Verify task is gone
    get_response = client.get(f"/tasks/{task_id}", headers={"Authorization": f"Bearer {token}"})
    assert get_response.status_code == 404


def test_delete_user_task_cross_user_access(
    client: TestClient, authenticated_user_and_token: dict, other_user_and_token: dict
):
    token1 = authenticated_user_and_token["token"]
    token2 = other_user_and_token["token"]

    # User 1 creates a task
    create_response = client.post(
        "/tasks/", headers={"Authorization": f"Bearer {token1}"}, json={"title": "User1's task to be deleted"}
    )
    task_id_user1 = create_response.json()["id"]

    # User 2 tries to delete User 1's task
    response = client.delete(f"/tasks/{task_id_user1}", headers={"Authorization": f"Bearer {token2}"})
    assert response.status_code == 404
    assert "Task not found or you don't have permission" in response.json()["detail"]


def test_toggle_task_completion_success(client: TestClient, authenticated_user_and_token: dict):
    user = authenticated_user_and_token["user"]
    token = authenticated_user_and_token["token"]

    # Create a task, initially incomplete
    create_response = client.post(
        "/tasks/", headers={"Authorization": f"Bearer {token}"}, json={"title": "Task to Toggle", "completed": False}
    )
    task_id = create_response.json()["id"]

    # Toggle to complete
    response = client.patch(f"/tasks/{task_id}/complete", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["completed"] is True

    # Toggle back to incomplete
    response = client.patch(f"/tasks/{task_id}/complete", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["completed"] is False


def test_toggle_task_completion_cross_user_access(
    client: TestClient, authenticated_user_and_token: dict, other_user_and_token: dict
):
    token1 = authenticated_user_and_token["token"]
    token2 = other_user_and_token["token"]

    # User 1 creates a task
    create_response = client.post(
        "/tasks/", headers={"Authorization": f"Bearer {token1}"}, json={"title": "User1's task to be toggled"}
    )
    task_id_user1 = create_response.json()["id"]

    # User 2 tries to toggle User 1's task
    response = client.patch(f"/tasks/{task_id_user1}/complete", headers={"Authorization": f"Bearer {token2}"})
    assert response.status_code == 404
    assert "Task not found or you don't have permission" in response.json()["detail"]
