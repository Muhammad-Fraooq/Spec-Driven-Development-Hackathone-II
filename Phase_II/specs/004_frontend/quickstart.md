# Quickstart: Todo Frontend Interface

This guide provides instructions on how to set up and run the frontend application.

## Prerequisites

-   Node.js (LTS version recommended)
-   npm or Yarn (preferred)
-   A running backend API (as per `002_api` quickstart)
-   Authentication system configured (as per `003_auth` quickstart)

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-url>/frontend
    ```

2.  **Install dependencies:**
    ```bash
    npm install
    # or
    yarn install
    ```

3.  **Configure environment variables:**
    Create a `.env.local` file in the `frontend` directory and add the following:
    ```
    NEXT_PUBLIC_API_BASE_URL="http://127.0.0.1:8000" # Replace with your backend API URL
    ```

## Running the application

```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`.

## Building for Production

```bash
npm run build
# or
yarn build
```
