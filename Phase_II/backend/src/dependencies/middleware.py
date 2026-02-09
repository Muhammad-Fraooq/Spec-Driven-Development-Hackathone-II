import logging
import time

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

logger = logging.getLogger(__name__)


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        start_time = time.time()

        # --- JWT Extraction (without validation) ---
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
            # In a real application, you would decode and potentially validate the token here.
            # For this task, we just extract and attach a placeholder payload.
            # Example of a decoded payload structure (for demonstration):
            # payload = {"sub": "user_id", "email": "user@example.com"}
            request.state.jwt_payload = {"token": token, "status": "extracted_unvalidated"}
            logger.debug(f"JWT extracted for request: {request.url.path}")
        else:
            request.state.jwt_payload = None
            logger.debug(f"No JWT found for request: {request.url.path}")

        # --- Process Request and Log Response ---
        response = await call_next(request)

        process_time = time.time() - start_time
        status_code = response.status_code
        client_host = request.client.host if request.client else "unknown"

        logger.info(
            f"Request: {request.method} {request.url.path} "
            f"from {client_host} - Status: {status_code} - "
            f"Response Time: {process_time:.4f}s"
        )

        return response
