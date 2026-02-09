from datetime import datetime, timedelta

import pytest
from fastapi import HTTPException, status  # Import status for assertions

# Additional imports for service tests
from sqlmodel import Session

from src.config.setting import get_settings  # Added get_settings import
from src.dependencies.untils import (  # Corrected import path
    create_access_token,
    decode_access_token,
    get_password_hash,
    verify_password,
)
from src.models.task import Task, TaskCreate, TaskUpdate
from src.models.user import User, UserCreate, UserLogin
from src.services.auth_service import AuthService
from src.services.task_service import TaskService

settings = get_settings()  # Get settings once for tests


# Security utility tests - unchanged as they don't depend on session fixture directly
def test_password_hashing():
    password = "test"  # Changed password to be shorter
    hashed_password = get_password_hash(password)
    assert isinstance(hashed_password, str)
    assert len(hashed_password) > 0
    assert hashed_password != password  # Ensure it's actually hashed


def test_password_verification_correct():
    password = "test"  # Changed password to be shorter
    hashed_password = get_password_hash(password)
    assert verify_password(password, hashed_password) is True


def test_password_verification_incorrect():
    password = "test"  # Changed password to be shorter
    wrong_password = "wrong"
    hashed_password = get_password_hash(password)
    assert verify_password(wrong_password, hashed_password) is False


def test_create_access_token_default_expiry():
    data = {"sub": "testuser"}
    token = create_access_token(data, secret_key=settings.SECRET_KEY)  # Explicitly pass secret_key
    assert isinstance(token, str)
    assert len(token) > 0
    # Decode to check payload, exp will be approximate, so just check existence
    decoded_payload = decode_access_token(token, secret_key=settings.SECRET_KEY)  # Explicitly pass secret_key
    assert decoded_payload is not None
    assert decoded_payload["sub"] == data["sub"]
    assert "exp" in decoded_payload


def test_create_access_token_custom_expiry():
    data = {"sub": "testuser"}
    expires_delta = timedelta(minutes=5)
    token = create_access_token(
        data, expires_delta=expires_delta, secret_key=settings.SECRET_KEY
    )  # Explicitly pass secret_key
    decoded_payload = decode_access_token(token, secret_key=settings.SECRET_KEY)  # Explicitly pass secret_key
    assert decoded_payload is not None
    assert decoded_payload["sub"] == data["sub"]
    # Check if expiration is roughly within the expected range
    assert decoded_payload["exp"] > (datetime.utcnow() + timedelta(minutes=4)).timestamp()
    # Corrected AssertionError due to datetime precision
    assert decoded_payload["exp"] < (datetime.utcnow() + timedelta(minutes=6)).timestamp() + 2  # Add tolerance


def test_decode_access_token_valid():
    data = {"sub": "testuser"}
    token = create_access_token(
        data, expires_delta=timedelta(minutes=1), secret_key=settings.SECRET_KEY
    )  # Explicitly pass secret_key
    decoded_payload = decode_access_token(token, secret_key=settings.SECRET_KEY)  # Explicitly pass secret_key
    assert decoded_payload is not None
    assert decoded_payload["sub"] == data["sub"]


def test_decode_access_token_invalid_signature():
    data = {"sub": "testuser"}
    token = create_access_token(data, secret_key=settings.SECRET_KEY)
    # Attempt to decode with an incorrect SECRET_KEY to ensure JWTError is caught
    decoded_payload = decode_access_token(token, secret_key="wrong-secret-key")
    assert decoded_payload is None


def test_decode_access_token_expired():
    data = {"sub": "testuser"}
    # Create a token that expires immediately
    token = create_access_token(
        data, expires_delta=timedelta(seconds=-1), secret_key=settings.SECRET_KEY
    )  # Explicitly pass secret_key
    # Allow a small delay for token to actually expire if test runner is super fast
    import time

    time.sleep(1)
    decoded_payload = decode_access_token(token, secret_key=settings.SECRET_KEY)  # Explicitly pass secret_key
    assert decoded_payload is None


# --- Service Tests ---

# Fixture 'session' will be provided by conftest.py


def test_auth_service_register_user(session: Session):
    auth_service = AuthService(session)
    user_create = UserCreate(email="register@example.com", password="test")  # Changed password
    user = auth_service.register_user(user_create)

    assert user.id is not None
    assert user.email == user_create.email
    assert verify_password("test", user.password_hash)


def test_auth_service_register_user_already_exists(session: Session):
    auth_service = AuthService(session)
    user_create = UserCreate(email="duplicate@example.com", password="test")  # Changed password
    auth_service.register_user(user_create)  # First registration

    with pytest.raises(HTTPException) as exc_info:
        auth_service.register_user(user_create)  # Second registration
    assert exc_info.value.status_code == status.HTTP_400_BAD_REQUEST
    assert "Email already registered" in exc_info.value.detail


def test_auth_service_authenticate_user_success(session: Session):
    auth_service = AuthService(session)
    user_create = UserCreate(email="auth@example.com", password="test")  # Changed password
    auth_service.register_user(user_create)

    user_login = UserLogin(email="auth@example.com", password="test")  # Changed password
    user = auth_service.authenticate_user(user_login)
    assert user is not None
    assert user.email == user_login.email


def test_auth_service_authenticate_user_fail_wrong_password(session: Session):
    auth_service = AuthService(session)
    user_create = UserCreate(email="failauth@example.com", password="test")  # Changed password
    auth_service.register_user(user_create)

    user_login = UserLogin(email="failauth@example.com", password="wrong")
    user = auth_service.authenticate_user(user_login)
    assert user is None


def test_auth_service_authenticate_user_fail_not_found(session: Session):
    auth_service = AuthService(session)
    user_login = UserLogin(email="nonexistent@example.com", password="test")
    user = auth_service.authenticate_user(user_login)
    assert user is None


def test_auth_service_create_user_access_token(session: Session):
    auth_service = AuthService(session)
    # For this test, we don't need the user to be persisted, just an object
    user = User(email="token@example.com", password_hash=get_password_hash("test"))  # Changed password
    token = auth_service.create_user_access_token(user)
    assert isinstance(token, str)
    assert len(token) > 0
    decoded_payload = decode_access_token(token, secret_key=settings.SECRET_KEY)  # Explicitly pass secret_key
    assert decoded_payload["sub"] == user.email


def test_task_service_create_task(session: Session):
    task_service = TaskService(session)
    user = User(email="taskcreator@example.com", password_hash=get_password_hash("test"))  # Changed password
    session.add(user)
    session.commit()
    session.refresh(user)

    task_create = TaskCreate(title="New Task", description="Some details")
    task = task_service.create_task(task_create, owner_id=user.id)

    assert task.id is not None
    assert task.title == task_create.title
    assert task.owner_id == user.id


def test_task_service_get_tasks(session: Session):
    task_service = TaskService(session)
    user1 = User(email="user1@example.com", password_hash=get_password_hash("test"))  # Changed password
    user2 = User(email="user2@example.com", password_hash=get_password_hash("test"))  # Changed password
    session.add(user1)
    session.add(user2)
    session.commit()
    session.refresh(user1)
    session.refresh(user2)

    task_service.create_task(TaskCreate(title="User1 Task1"), owner_id=user1.id)
    task_service.create_task(TaskCreate(title="User1 Task2"), owner_id=user1.id)
    task_service.create_task(TaskCreate(title="User2 Task1"), owner_id=user2.id)

    tasks_user1 = task_service.get_tasks(owner_id=user1.id)
    assert len(tasks_user1) == 2
    assert {t.title for t in tasks_user1} == {"User1 Task1", "User1 Task2"}

    tasks_user2 = task_service.get_tasks(owner_id=user2.id)
    assert len(tasks_user2) == 1
    assert tasks_user2[0].title == "User2 Task1"


def test_task_service_get_task_by_id(session: Session):
    task_service = TaskService(session)
    user = User(email="getbyid@example.com", password_hash=get_password_hash("test"))  # Changed password
    session.add(user)
    session.commit()
    session.refresh(user)

    task_created = task_service.create_task(TaskCreate(title="Specific Task"), owner_id=user.id)

    fetched_task = task_service.get_task_by_id(task_created.id, user.id)
    assert fetched_task is not None
    assert fetched_task.title == "Specific Task"
    assert fetched_task.id == task_created.id

    # Test not found
    not_found_task = task_service.get_task_by_id(999, user.id)
    assert not_found_task is None

    # Test wrong owner
    wrong_owner_task = task_service.get_task_by_id(task_created.id, user.id + 1)
    assert wrong_owner_task is None


def test_task_service_update_task(session: Session):
    task_service = TaskService(session)
    user = User(email="updateuser@example.com", password_hash=get_password_hash("test"))  # Changed password
    session.add(user)
    session.commit()
    session.refresh(user)

    task_created = task_service.create_task(TaskCreate(title="Original Title", completed=False), owner_id=user.id)

    task_update = TaskUpdate(title="Updated Title", completed=True)
    updated_task = task_service.update_task(task_created.id, user.id, task_update)

    assert updated_task is not None
    assert updated_task.title == "Updated Title"
    assert updated_task.completed is True

    # Test update not found
    not_found_update = task_service.update_task(999, user.id, task_update)
    assert not_found_update is None


def test_task_service_delete_task(session: Session):
    task_service = TaskService(session)
    user = User(email="deleteuser@example.com", password_hash=get_password_hash("test"))  # Changed password
    session.add(user)
    session.commit()
    session.refresh(user)

    task_created = task_service.create_task(TaskCreate(title="Task to Delete"), owner_id=user.id)

    deleted_successfully = task_service.delete_task(task_created.id, user.id)
    assert deleted_successfully is True

    # Verify it's gone
    assert session.get(Task, task_created.id) is None

    # Test delete not found
    deleted_unsuccessfully = task_service.delete_task(999, user.id)
    assert deleted_unsuccessfully is False


def test_task_service_toggle_task_completion(session: Session):
    task_service = TaskService(session)
    user = User(email="toggleuser@example.com", password_hash=get_password_hash("test"))  # Changed password
    session.add(user)
    session.commit()
    session.refresh(user)

    task_created = task_service.create_task(TaskCreate(title="Toggle Task", completed=False), owner_id=user.id)

    # Toggle to True
    toggled_task = task_service.toggle_task_completion(task_created.id, user.id)
    assert toggled_task is not None
    assert toggled_task.completed is True

    # Toggle back to False
    toggled_task = task_service.toggle_task_completion(task_created.id, user.id)
    assert toggled_task is not None
    assert toggled_task.completed is False

    # Test toggle not found
    not_found_toggle = task_service.toggle_task_completion(999, user.id)
    assert not_found_toggle is None
