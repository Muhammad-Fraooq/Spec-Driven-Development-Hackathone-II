from datetime import timedelta

import pytest
from backend.src.dependencies.untils import create_access_token, get_password_hash
from fastapi import HTTPException
from fastapi.testclient import TestClient  # Used for integration tests
from sqlmodel import Session

from src.dependencies.auth import get_current_user
from src.models.user import User

# from app.database import get_session as get_db_session # Removed from here, only needed in conftest for mocking app.dependency_overrides

# The 'session' and 'client' fixtures will be provided by conftest.py


@pytest.fixture(name="test_user")
def test_user_fixture(session: Session):
    email = "test@example.com"
    password = "test"  # Changed password to be shorter
    hashed_password = get_password_hash(password)
    user = User(email=email, password_hash=hashed_password)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def test_get_current_user_valid_token(session: Session, test_user: User):
    token_value = create_access_token({"sub": test_user.email})  # Use a distinct variable name

    # Mock the Depends(oauth2_scheme) to return our token directly
    def mock_oauth2_scheme():
        return token_value

    current_user = get_current_user(session=session, token=mock_oauth2_scheme())  # Fixed call
    assert current_user.id == test_user.id
    assert current_user.email == test_user.email


def test_get_current_user_invalid_token(session: Session):
    invalid_token_value = "invalid.jwt.token"  # Use a distinct variable name

    def mock_oauth2_scheme():
        return invalid_token_value

    with pytest.raises(HTTPException) as exc_info:
        get_current_user(session=session, token=mock_oauth2_scheme())  # Fixed call
    assert exc_info.value.status_code == 401
    assert "Could not validate credentials" in exc_info.value.detail


def test_get_current_user_expired_token(session: Session, test_user: User):
    expired_token_value = create_access_token(
        {"sub": test_user.email}, expires_delta=timedelta(seconds=-1)
    )  # Use a distinct variable name

    def mock_oauth2_scheme():
        return expired_token_value

    # Small delay to ensure token is expired
    import time

    time.sleep(1)

    with pytest.raises(HTTPException) as exc_info:
        get_current_user(session=session, token=mock_oauth2_scheme())  # Fixed call
    assert exc_info.value.status_code == 401
    assert "Could not validate credentials" in exc_info.value.detail


def test_get_current_user_user_not_found(session: Session):
    # Create token for a user that does not exist in the DB
    non_existent_email = "nonexistent@example.com"
    token_value = create_access_token({"sub": non_existent_email})  # Use a distinct variable name

    def mock_oauth2_scheme():
        return token_value

    with pytest.raises(HTTPException) as exc_info:
        get_current_user(session=session, token=mock_oauth2_scheme())  # Fixed call
    assert exc_info.value.status_code == 401
    assert "Could not validate credentials" in exc_info.value.detail


def test_get_current_user_missing_sub_in_token(session: Session, test_user: User):
    # Create token without 'sub' field
    token_without_sub_value = create_access_token({"some_other_field": "value"})  # Use a distinct variable name

    def mock_oauth2_scheme():
        return token_without_sub_value

    with pytest.raises(HTTPException) as exc_info:
        get_current_user(session=session, token=mock_oauth2_scheme())  # Fixed call
    assert exc_info.value.status_code == 401
    assert "Could not validate credentials" in exc_info.value.detail


# --- Auth Router Integration Tests ---


def test_register_user_success(client: TestClient):
    response = client.post(
        "/auth/register",
        json={"email": "newuser@example.com", "password": "test"},  # Changed password
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "newuser@example.com"
    assert "id" in data
    assert data["is_active"] is True


def test_register_user_duplicate_email(client: TestClient):
    client.post(
        "/auth/register",
        json={"email": "existing@example.com", "password": "test"},  # Changed password
    )
    response = client.post("/auth/register", json={"email": "existing@example.com", "password": "anotherpassword"})
    assert response.status_code == 400
    assert "Email already registered" in response.json()["detail"]


def test_login_for_access_token_success(client: TestClient):
    # First, register a user
    client.post(
        "/auth/register",
        json={"email": "loginuser@example.com", "password": "test"},  # Changed password
    )
    # Then, try to log in
    response = client.post(
        "/auth/token",
        json={"email": "loginuser@example.com", "password": "test"},  # Changed password
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_for_access_token_incorrect_password(client: TestClient):
    # First, register a user
    client.post(
        "/auth/register",
        json={"email": "wrongpass@example.com", "password": "test"},  # Changed password
    )
    # Then, try to log in with wrong password
    response = client.post("/auth/token", json={"email": "wrongpass@example.com", "password": "incorrectpassword"})
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]


def test_login_for_access_token_non_existent_user(client: TestClient):
    response = client.post("/auth/token", json={"email": "nonexistent@example.com", "password": "somepassword"})
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]
