# Data Model: Todo Frontend Interface

This document outlines the data models and structures relevant to the frontend interface. These models largely mirror the API response structures and include client-side specific state.

## Entities (Consumed from API)

The frontend will consume and display data for the following entities, primarily as defined by the backend's API (`specs/002_api/contracts/todo_api.yaml`):

-   **User**: Basic user information, primarily for display and authentication context.
-   **Task**: Full task details (id, title, description, completed, user_id, created_at, updated_at).

## UI State Models

These are models specific to the frontend's internal state management.

-   **AuthState**:
    -   `isAuthenticated`: Boolean (Is the user logged in?)
    -   `user`: User object (Authenticated user's data)
    -   `isLoading`: Boolean (Is an authentication request in progress?)
    -   `error`: String (Authentication error message)

-   **TaskState**:
    -   `tasks`: Array of Task objects (Currently displayed tasks)
    -   `isLoading`: Boolean (Are tasks currently being fetched?)
    -   `error`: String (Task fetching error message)
    -   `selectedTaskId`: String (ID of the task currently being viewed/edited)

## Data Flow Contracts

The interaction between UI components and the API will adhere to implicit contracts defined by:
-   API request/response structures.
-   TypeScript interfaces for props passed between components.
-   Context API or Zustand store contracts.
