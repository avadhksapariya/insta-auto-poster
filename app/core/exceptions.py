import logging
from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.shared.responses import failure

logger = logging.getLogger(__name__)


# Base Exception
class AppError(Exception):
    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    error_code: str = "INTERNAL_ERROR"

    def __init__(self, message: str, data: Any = None) -> None:
        self.message = message
        self.data = data
        super().__init__(message)


# Project Exceptions
# ─────────────────────────────────────────────


class BadRequestError(AppError):
    status_code = status.HTTP_400_BAD_REQUEST
    error_code = "BAD_REQUEST"


class NotFoundError(AppError):
    status_code = status.HTTP_404_NOT_FOUND
    error_code = "NOT_FOUND"


# Raised when Ollama or Instagram Graph API fails or is unreachable.
class ServiceUnavailableError(AppError):
    status_code = status.HTTP_502_BAD_GATEWAY
    error_code = "SERVICE_UNAVAILABLE"


# Raised when Playwright fails to render the HTML template to JPEG.
class RenderError(AppError):
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    error_code = "RENDER_ERROR"


# Exception Handlers
# ─────────────────────────────────────────────


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
        logger.warning(
            "Application error: %s — %s [%s]",
            exc.error_code,
            exc.message,
            request.url.path,
        )
        return failure(
            message=exc.message,
            status_code=exc.status_code,
            data=exc.data,
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        return failure(
            message=str(exc.detail),
            status_code=exc.status_code,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        errors = [
            {
                "field": ".".join(str(loc) for loc in err["loc"]),
                "message": err["msg"],
            }
            for err in exc.errors()
        ]
        logger.warning("Validation failed [%s]: %s", request.url.path, errors)
        return failure(
            message="Request validation failed",
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            data=errors,
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        logger.exception("Unhandled exception at %s: %s", request.url.path, exc)
        return failure(
            message="An unexpected error occurred. Please try again later.",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
