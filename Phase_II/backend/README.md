# Todo Backend

This is the backend for the Todo Full-Stack Web Application, built with FastAPI, SQLModel, and PostgreSQL (Neon).

## Features

- User authentication (registration, login, token generation)
- User-specific task management (CRUD operations)
- Database schema creation on startup
- Basic logging
- Health check endpoint

## Development Setup

### Prerequisites

- Python 3.13+
- `uv` (for dependency management)
- A running PostgreSQL database (e.g., [Neon Serverless PostgreSQL](https://neon.tech/))

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-url>/Phase_II/backend
    ```

2.  **Install dependencies using `uv`:**
    ```bash
    uv sync
    ```
    This will install all project and development dependencies defined in `pyproject.toml`.

3.  **Configure environment variables:**
    Create a `.env` file in the `backend/` directory with your database connection string:
    ```
    DATABASE_URL="postgresql+psycopg2://<user>:<password>@<host>:<port>/<dbname>"
    SECRET_KEY="your-super-secret-key" # IMPORTANT: Change this to a strong, random key
    ```
    For Neon, the `DATABASE_URL` might look like:
    `DATABASE_URL="postgresql+psycopg2://user:password@ep-xxxx-xxxx.us-east-2.aws.neon.tech/dbname"`

### Running the Application

To start the FastAPI application:

```bash
uv run uvicorn src.main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

### Endpoints

-   **`/`**: Welcome message.
-   **`/health`**: Basic health check endpoint.
-   **`/auth/*`**: User authentication endpoints (registration, login).
-   **`/tasks/*`**: Task management endpoints (CRUD operations for authenticated users).

### Testing

To run the unit and integration tests:

```bash
uv run pytest
```

### Code Quality

This project uses `ruff` for code linting and formatting.

To run `ruff` checks:

```bash
uv run ruff check .
```

To automatically fix issues (where possible):

```bash
uv run ruff check . --fix
```
