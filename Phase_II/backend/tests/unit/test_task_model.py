from datetime import datetime

from sqlmodel import Session

from src.models.task import Task
from src.models.user import User


def test_create_task(session: Session):
    user = User(username="taskuser", email="task@example.com", hashed_password="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(title="Test Task", description="This is a test task.", user_id=user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.id is not None
    assert task.title == "Test Task"
    assert task.description == "This is a test task."
    assert task.completed is False
    assert task.user_id == user.id
    assert isinstance(task.created_at, datetime)
    assert isinstance(task.updated_at, datetime)
    assert task.created_at <= task.updated_at  # updated_at might be slightly after created_at
    assert task.user.id == user.id


def test_task_timestamps_on_update(session: Session):
    user = User(username="updatetaskuser", email="updatetask@example.com", hashed_password="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(title="Update Task", user_id=user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    old_updated_at = task.updated_at
    old_created_at = task.created_at

    task.completed = True
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.updated_at > old_updated_at
    assert task.created_at == old_created_at  # created_at should not change    assert task.completed is True


def test_task_relationship_user(session: Session):
    user = User(username="reluser", email="rel@example.com", hashed_password="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(title="Relationship Task", user_id=user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.user is not None
    assert task.user.id == user.id
    assert task.user.username == user.username
