# Quickstart: Backend Core

This guide provides instructions for setting up and running the backend services.

## Prerequisites

- Python 3.13+
- UV for dependency management
- A running Neon Serverless PostgreSQL instance

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-url>/backend
    ```

2.  **Install dependencies:**
    ```bash
    uv pip install
    ```

3.  **Configure environment variables:**
    Create a `.env` file in the `backend` directory and add the following:
    ```
    DATABASE_URL="<your-neon-database-url>"
    ```

## Running the application

```bash
uv run uvicorn src.main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.
