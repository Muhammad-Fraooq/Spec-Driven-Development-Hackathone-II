import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from src.models.task import Task
from src.models.user import User


@pytest.fixture
def auth_user(session: Session) -> User:
    user = User(username="authuser_router", email="auth@example.com", hashed_password="secure")
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def test_create_task_endpoint(client: TestClient, auth_user: User):
    task_data = {"title": "Router Task", "description": "Description from router"}
    response = client.post("/tasks/", json=task_data)

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Router Task"
    assert data["description"] == "Description from router"
    assert data["user_id"] == auth_user.id
    assert data["completed"] is False


def test_get_tasks_endpoint(client: TestClient, auth_user: User, session: Session):
    task1 = Task(title="User Task 1", user_id=auth_user.id)
    task2 = Task(title="User Task 2", user_id=auth_user.id)
    session.add(task1)
    session.add(task2)
    session.commit()

    response = client.get("/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert any(task["title"] == "User Task 1" for task in data)
    assert any(task["title"] == "User Task 2" for task in data)


def test_get_single_task_endpoint(client: TestClient, auth_user: User, session: Session):
    task = Task(title="Single Task", user_id=auth_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    response = client.get(f"/tasks/{task.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Single Task"
    assert data["user_id"] == auth_user.id

    # Test for non-existent task
    response = client.get("/tasks/999")
    assert response.status_code == 404


def test_update_task_endpoint(client: TestClient, auth_user: User, session: Session):
    task = Task(title="Old Title", description="Old Desc", user_id=auth_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    update_data = {"title": "New Title", "completed": True}
    response = client.put(f"/tasks/{task.id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New Title"
    assert data["completed"] is True
    assert data["description"] == "Old Desc"  # Description should be unchanged if not provided

    # Test updating non-existent task
    response = client.put("/tasks/999", json={"title": "Non Existent Update"})
    assert response.status_code == 404


def test_delete_task_endpoint(client: TestClient, auth_user: User, session: Session):
    task = Task(title="Task to Delete", user_id=auth_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    response = client.delete(f"/tasks/{task.id}")
    assert response.status_code == 204

    # Verify task is deleted from DB
    deleted_task = session.get(Task, task.id)
    assert deleted_task is None

    # Test deleting non-existent task
    response = client.delete("/tasks/999")
    assert response.status_code == 404
