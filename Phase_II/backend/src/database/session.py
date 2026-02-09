from collections.abc import Generator

from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.engine import Engine

from src.config.setting import get_settings

settings = get_settings()

# =========================
# Engine Configuration
# =========================
def create_db_engine() -> Engine:
    # Check if using SQLite or PostgreSQL
    db_url = str(settings.DATABASE_URL)
    if db_url.startswith("sqlite"):
        # SQLite doesn't support connection pooling or SSL
        connect_args = {}
    else:
        # PostgreSQL-specific settings
        connect_args = {
            "sslmode": "require",      # Required by Neon
        }
    
    return create_engine(
        db_url,
        echo=settings.ENVIRONMENT == "development", # SQL logs only in dev
        pool_pre_ping=True,            # Detect dropped connections (Neon safe)
        pool_size=settings.DB_POOL_SIZE if not db_url.startswith("sqlite") else 5,
        max_overflow=settings.DB_MAX_OVERFLOW if not db_url.startswith("sqlite") else 0,
        pool_timeout=settings.DB_POOL_TIMEOUT if not db_url.startswith("sqlite") else 30,
        connect_args=connect_args,
    )


engine: Engine = create_db_engine()

# =========================
# Database Initialization
# =========================
def init_db() -> None:
    """
    Create database tables.
    NOTE:
    - Used ONLY for local/dev
    - Production should use Alembic migrations
    """
    SQLModel.metadata.create_all(bind=engine)


# =========================
# Session Dependency
# =========================
def get_session() -> Generator[Session, None, None]:
    """
    FastAPI dependency for DB session.
    Automatically handles session lifecycle.
    """
    with Session(engine) as session:
        try:
            yield session
        finally:
            session.close()
