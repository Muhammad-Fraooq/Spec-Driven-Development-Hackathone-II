import pytest
from pydantic import ValidationError
from sqlmodel import Session

from src.models.task import Task, TaskCreate, TaskRead, TaskUpdate
from src.models.user import User, UserCreate, UserLogin, UserRead

# The 'session' fixture will be provided by conftest.py


def test_create_user(session: Session):
    user = User(email="test@example.com", password_hash="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)
    assert user.id is not None
    assert user.email == "test@example.com"


def test_create_task(session: Session):
    user = User(email="taskowner@example.com", password_hash="hashedtaskpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(title="Test Task", owner_id=user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.id is not None
    assert task.title == "Test Task"
    assert task.owner_id == user.id


def test_user_tasks_relationship(session: Session):
    user = User(email="userwithtasks@example.com", password_hash="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    task1 = Task(title="User Task 1", owner_id=user.id)
    task2 = Task(title="User Task 2", owner_id=user.id)
    session.add(task1)
    session.add(task2)
    session.commit()
    session.refresh(task1)
    session.refresh(task2)
    session.refresh(user)  # Refresh user to load tasks

    assert len(user.tasks) == 2
    assert user.tasks[0].title == "User Task 1"
    assert user.tasks[1].title == "User Task 2"


def test_read_user(session: Session):
    user = User(email="readuser@example.com", password_hash="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    fetched_user = session.get(User, user.id)
    assert fetched_user is not None
    assert fetched_user.email == user.email


def test_read_task(session: Session):
    user = User(email="readtaskowner@example.com", password_hash="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(title="Read Task", owner_id=user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    fetched_task = session.get(Task, task.id)
    assert fetched_task is not None
    assert fetched_task.title == task.title
    assert fetched_task.owner.email == user.email


def test_update_task(session: Session):
    user = User(email="updatetaskowner@example.com", password_hash="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(title="Old Title", owner_id=user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    task.title = "New Title"
    task.completed = True
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.title == "New Title"
    assert task.completed is True


def test_delete_user(session: Session):
    user = User(email="deleteuser@example.com", password_hash="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    session.delete(user)
    session.commit()

    deleted_user = session.get(User, user.id)
    assert deleted_user is None


def test_delete_task(session: Session):
    user = User(email="deletetaskowner@example.com", password_hash="hashedtaskpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(title="Task to Delete", owner_id=user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    session.delete(task)
    session.commit()

    deleted_task = session.get(Task, task.id)
    assert deleted_task is None


# --- Schema Tests ---


def test_user_create_schema_valid():
    user_data = {"email": "create@example.com", "password": "securepassword"}
    user_create = UserCreate(**user_data)
    assert user_create.email == user_data["email"]
    assert user_create.password == user_data["password"]


def test_user_create_schema_invalid_missing_password():
    user_data = {"email": "invalid@example.com"}
    with pytest.raises(ValidationError):
        UserCreate(**user_data)


def test_user_read_schema_valid():
    user_data = {"id": 1, "email": "read@example.com", "is_active": True}
    user_read = UserRead(**user_data)
    assert user_read.id == user_data["id"]
    assert user_read.email == user_data["email"]
    assert user_read.is_active == user_data["is_active"]


def test_user_login_schema_valid():
    login_data = {"email": "login@example.com", "password": "loginpassword"}
    user_login = UserLogin(**login_data)
    assert user_login.email == login_data["email"]
    assert user_login.password == login_data["password"]


def test_task_create_schema_valid():
    task_data = {"title": "New Task Title", "description": "Some description"}
    task_create = TaskCreate(**task_data)
    assert task_create.title == task_data["title"]
    assert task_create.description == task_data["description"]
    assert task_create.completed is False  # Default value


def test_task_create_schema_invalid_missing_title():
    task_data = {"description": "Missing title"}
    with pytest.raises(ValidationError):
        TaskCreate(**task_data)


def test_task_read_schema_valid():
    task_data = {"id": 1, "title": "Read Task", "owner_id": 101}
    task_read = TaskRead(**task_data)
    assert task_read.id == task_data["id"]
    assert task_read.title == task_data["title"]
    assert task_read.owner_id == task_data["owner_id"]


def test_task_update_schema_valid_partial():
    task_data = {"title": "Updated Title"}
    task_update = TaskUpdate(**task_data)
    assert task_update.title == task_data["title"]
    assert task_update.description is None
    assert task_update.completed is None


def test_task_update_schema_valid_full():
    task_data = {"title": "Fully Updated", "description": "New desc", "completed": True}
    task_update = TaskUpdate(**task_data)
    assert task_update.title == task_data["title"]
    assert task_update.description == task_data["description"]
    assert task_update.completed == task_data["completed"]
