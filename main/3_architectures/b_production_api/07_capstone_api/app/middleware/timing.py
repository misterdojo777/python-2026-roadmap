"""
Request Timing Middleware
=========================

Measures and logs request processing time.

Key concepts:
- Middleware for cross-cutting concerns
- Performance monitoring
- Request/response interception
"""

import time
from typing import Callable

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware


class TimingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to measure request processing time.

    Adds X-Process-Time header to all responses.
    """

    async def dispatch(
        self,
        request: Request,
        call_next: Callable,
    ) -> Response:
        """
        Process each request and add timing information.

        Args:
            request: Incoming request
            call_next: Next middleware/endpoint in chain

        Returns:
            Response with timing header
        """
        start_time = time.perf_counter()

        # Process request
        response = await call_next(request)

        # Calculate processing time
        process_time = time.perf_counter() - start_time

        # Add custom header
        response.headers["X-Process-Time"] = f"{process_time:.4f}s"

        return response
