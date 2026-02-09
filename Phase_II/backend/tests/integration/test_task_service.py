import pytest
from sqlmodel import Session

from src.models.task import Task
from src.models.user import User
from src.services.task_service import TaskService


@pytest.fixture
def user_in_db(session: Session):
    user = User(username="testuser_service", email="service@example.com", hashed_password="hashed")
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def test_create_task_service(session: Session, user_in_db: User):
    task_service = TaskService(session)
    task = task_service.create_task(user=user_in_db, title="Service Task", description="Description for service task")

    assert task.id is not None
    assert task.title == "Service Task"
    assert task.description == "Description for service task"
    assert task.user_id == user_in_db.id

    retrieved_task = session.get(Task, task.id)
    assert retrieved_task is not None
    assert retrieved_task.title == "Service Task"


def test_get_tasks_service(session: Session, user_in_db: User):
    task_service = TaskService(session)
    task_service.create_task(user=user_in_db, title="Task 1")
    task_service.create_task(user=user_in_db, title="Task 2")

    tasks = task_service.get_tasks(user=user_in_db)
    assert len(tasks) == 2
    assert any(task.title == "Task 1" for task in tasks)
    assert any(task.title == "Task 2" for task in tasks)


def test_get_task_service(session: Session, user_in_db: User):
    task_service = TaskService(session)
    created_task = task_service.create_task(user=user_in_db, title="Specific Task")

    retrieved_task = task_service.get_task(user=user_in_db, task_id=created_task.id)
    assert retrieved_task is not None
    assert retrieved_task.title == "Specific Task"

    # Test getting a task that doesn't belong to the user
    another_user = User(username="another", email="another@example.com", hashed_password="hashed")
    session.add(another_user)
    session.commit()
    session.refresh(another_user)

    non_owned_task = task_service.get_task(user=another_user, task_id=created_task.id)
    assert non_owned_task is None


def test_update_task_service(session: Session, user_in_db: User):
    task_service = TaskService(session)
    created_task = task_service.create_task(user=user_in_db, title="Old Title", description="Old Desc")

    updated_task = task_service.update_task(user=user_in_db, task_id=created_task.id, title="New Title", completed=True)

    assert updated_task is not None
    assert updated_task.title == "New Title"
    assert updated_task.description == "Old Desc"  # Description should remain unchanged
    assert updated_task.completed is True

    # Test updating a task that doesn't exist
    non_existent_task = task_service.update_task(user=user_in_db, task_id=999, title="Non Existent")
    assert non_existent_task is None


def test_delete_task_service(session: Session, user_in_db: User):
    task_service = TaskService(session)
    created_task = task_service.create_task(user=user_in_db, title="Task to Delete")

    assert task_service.delete_task(user=user_in_db, task_id=created_task.id) is True

    retrieved_task = session.get(Task, created_task.id)
    assert retrieved_task is None

    # Test deleting a task that doesn't exist
    assert task_service.delete_task(user=user_in_db, task_id=999) is False
