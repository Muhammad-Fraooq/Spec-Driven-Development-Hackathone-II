# Quickstart: Todo API Endpoints

This guide provides instructions on how to interact with the Todo API.

## Base URL

The API base URL will be `http://127.0.0.1:8000` (or your deployed backend URL).

## Authentication

API requests will require authentication. Please refer to the `003_auth` feature documentation for details on obtaining and using authentication tokens.

## Example API Calls

### Get all tasks for a user

```bash
curl -X GET "http://127.0.0.1:8000/api/{user_id}/tasks" 
     -H "Authorization: Bearer <your-auth-token>"
```

### Create a new task

```bash
curl -X POST "http://127.0.0.1:8000/api/{user_id}/tasks" 
     -H "Content-Type: application/json" 
     -H "Authorization: Bearer <your-auth-token>" 
     -d '{
           "title": "Buy groceries",
           "description": "Milk, eggs, bread"
         }'
```

## Further Documentation

For a complete list of endpoints, request/response schemas, and error codes, refer to the OpenAPI specification located at `specs/002_api/contracts/openapi.yaml`.
