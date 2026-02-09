# Data Model: Backend Core

This document outlines the data models for the core backend services, based on the requirements in `spec.md`.

## Entity: User

Represents a user of the application.

**Fields:**
- `id`: Unique identifier (Primary Key)
- `username`: String, unique
- `email`: String, unique
- `hashed_password`: String
- `created_at`: DateTime
- `updated_at`: DateTime

**Relationships:**
- A `User` can have many `Tasks`.

## Entity: Task

Represents a todo item.

**Fields:**
- `id`: Unique identifier (Primary Key)
- `user_id`: Foreign Key to `User.id`
- `title`: String
- `description`: String (optional)
- `completed`: Boolean, default `false`
- `created_at`: DateTime
- `updated_at`: DateTime

**Relationships:**
- A `Task` belongs to one `User`.
