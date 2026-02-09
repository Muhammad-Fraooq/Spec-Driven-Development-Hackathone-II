# Quickstart: User Authentication and Authorization

This guide provides instructions on how to set up and interact with the authentication system.

## Prerequisites

- A running backend service (as per `001_backend` quickstart)
- Better Auth integrated into the backend

## API Endpoints

### User Registration (Signup)

```bash
curl -X POST "http://127.0.0.1:8000/auth/signup" 
     -H "Content-Type: application/json" 
     -d '{
           "username": "newuser",
           "email": "newuser@example.com",
           "password": "securepassword123"
         }'
```

### User Login (Signin)

```bash
curl -X POST "http://127.0.0.1:8000/auth/signin" 
     -H "Content-Type: application/json" 
     -d '{
           "username": "newuser",
           "password": "securepassword123"
         }'
```
This will return an `access_token` and `token_type` which should be used for subsequent authenticated requests.

### User Logout

```bash
curl -X POST "http://127.0.0.1:8000/auth/logout" 
     -H "Authorization: Bearer <your-access-token>"
```

## Integration Notes

- The `access_token` obtained from `signin` should be included in the `Authorization` header as a Bearer token for all protected API endpoints (e.g., `/api/{user_id}/tasks`).
- Password hashing and token management will be handled by the Better Auth library.
