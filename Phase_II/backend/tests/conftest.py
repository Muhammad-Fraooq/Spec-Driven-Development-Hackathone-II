import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine

from src.config.setting import Settings
from src.database.session import get_session
from src.main import app

# --- General Test Setup ---

# Override settings for testing environment
settings = Settings()
settings.DATABASE_URL = "sqlite:///./test.db"  # Use a dedicated test database
settings.ENVIRONMENT = "testing"

# Create a test engine for the entire test suite
test_engine = create_engine(settings.DATABASE_URL, echo=False, connect_args={"check_same_thread": False})


@pytest.fixture(name="session")
def session_fixture():
    """Provides a test database session for each test.
    Creates and drops tables before/after each test.
    """
    SQLModel.metadata.create_all(test_engine)  # Create tables
    with Session(test_engine) as session:
        yield session
    SQLModel.metadata.drop_all(test_engine)  # Drop tables after tests


@pytest.fixture(name="client")
def client_fixture(session: Session):
    """Provides a FastAPI test client with overridden dependencies."""

    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()  # Clear overrides after test
