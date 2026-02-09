# Data Model: User Authentication and Authorization

This document outlines the data models for user authentication and authorization within the application.

## Entity: User (Authentication Context)

This represents the user from the perspective of the authentication system, containing necessary fields for registration, login, and token management.

**Fields:**
- `id`: Unique identifier (Primary Key) - references the main User ID from `001_backend`.
- `username`: String, unique (for login)
- `email`: String, unique (for login)
- `hashed_password`: String (securely stored password hash)
- `is_active`: Boolean (account status)
- `is_superuser`: Boolean (admin privileges)

**Relationships:**
- This `User` model is closely related to the `User` entity defined in `specs/001_backend/data-model.md`. It extends that core user concept with authentication-specific attributes.
