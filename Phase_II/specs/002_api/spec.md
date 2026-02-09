# Todo API Endpoints Specification

## Purpose
To define the precise contract and behavior of the RESTful API endpoints for managing user-specific todo tasks, ensuring consistency and clear communication between frontend and backend components.

## Scope
### In Scope
- Definition of all task-related API endpoints (GET, POST, PUT, DELETE, PATCH)
- Request and response formats (JSON)
- Error handling and status codes
- Parameter validation

### Out of Scope
- Implementation details of the backend logic (covered in `001_backend`)
- User authentication and authorization (covered in `003_auth`)
- Frontend consumption of these APIs (covered in `004_frontend`)

## Functional Requirements
- **FR1:** The API SHALL provide an endpoint to retrieve all tasks for a specific authenticated user.
    - **Method:** `GET`
    - **Path:** `/api/{user_id}/tasks`
    - **Response:** `200 OK` with a JSON array of task objects (each containing ID, title, description, completed status, etc.). `401 Unauthorized` if `user_id` does not match authenticated user or token is invalid.
- **FR2:** The API SHALL provide an endpoint to create a new task for a specific authenticated user.
    - **Method:** `POST`
    - **Path:** `/api/{user_id}/tasks`
    - **Request Body:** JSON object containing task details (e.g., title, description).
    - **Response:** `201 Created` with the newly created task object including its ID. `400 Bad Request` for invalid input. `401 Unauthorized`.
- **FR3:** The API SHALL provide an endpoint to retrieve a specific task for an authenticated user.
    - **Method:** `GET`
    - **Path:** `/api/{user_id}/tasks/{id}`
    - **Response:** `200 OK` with the task object. `404 Not Found` if task does not exist for the user. `401 Unauthorized`.
- **FR4:** The API SHALL provide an endpoint to update an existing task for a specific authenticated user.
    - **Method:** `PUT`
    - **Path:** `/api/{user_id}/tasks/{id}`
    - **Request Body:** JSON object with updated task details.
    - **Response:** `200 OK` with the updated task object. `400 Bad Request`. `404 Not Found`. `401 Unauthorized`.
- **FR5:** The API SHALL provide an endpoint to delete a specific task for an authenticated user.
    - **Method:** `DELETE`
    - **Path:** `/api/{user_id}/tasks/{id}`
    - **Response:** `204 No Content` on successful deletion. `404 Not Found`. `401 Unauthorized`.
- **FR6:** The API SHALL provide an endpoint to toggle the completion status of a specific task for an authenticated user.
    - **Method:** `PATCH`
    - **Path:** `/api/{user_id}/tasks/{id}/complete`
    - **Response:** `200 OK` with the updated task object. `404 Not Found`. `401 Unauthorized`.
- **FR7:** All API responses SHALL use JSON format.
- **FR8:** API endpoints SHALL enforce `user_id` matching the authenticated user's ID for all user-specific operations.

## Non-Functional Requirements
- **NFR1: Consistency:** All API endpoints SHALL follow RESTful principles and maintain consistent naming conventions, request/response structures, and error handling.
- **NFR2: Documentation:** All API endpoints SHALL be self-describing through clear and comprehensive documentation (e.g., OpenAPI/Swagger).
- **NFR3: Performance:** API response times SHALL meet the performance requirements defined in `001_backend`.
- **NFR4: Security:** API endpoints SHALL be protected against common web vulnerabilities and enforce authentication/authorization as defined in `002_auth`.

## Constraints
- API contract MUST adhere strictly to the provided fixed API contract.
- All API communication MUST be stateless.
- Error responses MUST be standardized and informative.

## Acceptance Criteria
- **AC1:** A `GET /api/{user_id}/tasks` request with a valid token returns a `200 OK` status and a JSON array of tasks belonging to `user_id`.
- **AC2:** A `POST /api/{user_id}/tasks` request with a valid token and body returns a `201 Created` status and the new task object.
- **AC3:** A `GET /api/{user_id}/tasks/{id}` request for an existing task with a valid token returns a `200 OK` and the task object.
- **AC4:** A `PUT /api/{user_id}/tasks/{id}` request with a valid token and body updates the task and returns a `200 OK`.
- **AC5:** A `DELETE /api/{user_id}/tasks/{id}` request with a valid token for an existing task returns a `204 No Content`.
- **AC6:** A `PATCH /api/{user_id}/tasks/{id}/complete` request with a valid token toggles the task's completion status and returns a `200 OK`.
- **AC7:** Requests to any API endpoint with an invalid or missing token return a `401 Unauthorized`.
- **AC8:** Requests attempting to access another user's `user_id` data return a `401 Unauthorized` or `403 Forbidden` error.
- **AC9:** Invalid request bodies (e.g., missing required fields) return a `400 Bad Request` with descriptive error messages.