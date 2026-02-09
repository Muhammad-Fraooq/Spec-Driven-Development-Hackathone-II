from datetime import datetime

from sqlmodel import Session

from src.models.user import User


def test_create_user(session: Session):
    user = User(username="testuser", email="test@example.com", hashed_password="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    assert user.id is not None
    assert user.username == "testuser"
    assert user.email == "test@example.com"
    assert user.hashed_password == "hashedpassword"
    assert isinstance(user.created_at, datetime)
    assert isinstance(user.updated_at, datetime)
    assert user.created_at <= user.updated_at  # updated_at might be slightly after created_at


def test_user_timestamps_on_update(session: Session):
    user = User(username="updateuser", email="update@example.com", hashed_password="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)

    old_updated_at = user.updated_at
    old_created_at = user.created_at

    user.email = "new_update@example.com"
    session.add(user)
    session.commit()
    session.refresh(user)

    assert user.updated_at > old_updated_at
    assert user.created_at == old_created_at  # created_at should not change


def test_user_relationships_tasks(session: Session):
    # This test will require the Task model to be defined
    # For now, we can just test the relationship property exists
    user = User(username="userwithtask", email="task@example.com", hashed_password="hashedpassword")
    assert hasattr(user, "tasks")
    assert user.tasks == []  # Initially no tasks
