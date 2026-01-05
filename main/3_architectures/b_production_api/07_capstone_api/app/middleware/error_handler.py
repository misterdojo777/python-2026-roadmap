"""
Error Handler Middleware
========================

Global error handling for consistent error responses.

Key concepts:
- Centralized error handling
- Consistent error format
- Error logging
"""

import logging

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

logger = logging.getLogger(__name__)


async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """
    Handle HTTP exceptions.

    Returns consistent error format:
    {
        "detail": "Error message",
        "status_code": 404
    }
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.detail,
            "status_code": exc.status_code,
        },
    )


async def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse:
    """
    Handle database integrity errors (unique constraints, foreign keys, etc.).

    Converts database errors to user-friendly messages.
    """
    logger.error(f"Database integrity error: {exc}")

    error_msg = "A database constraint was violated"

    # Try to extract useful info from error message
    if "unique" in str(exc).lower():
        error_msg = "This value already exists and must be unique"
    elif "foreign key" in str(exc).lower():
        error_msg = "Referenced record does not exist"

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "detail": error_msg,
            "status_code": status.HTTP_400_BAD_REQUEST,
        },
    )


async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    Handle unexpected exceptions.

    Logs full error but returns generic message to user for security.
    """
    logger.exception("Unexpected error occurred")

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "An internal server error occurred",
            "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
        },
    )


def add_error_handlers(app: FastAPI) -> None:
    """
    Add all error handlers to FastAPI app.

    Usage:
        app = FastAPI()
        add_error_handlers(app)
    """
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(IntegrityError, integrity_error_handler)
    app.add_exception_handler(Exception, general_exception_handler)
