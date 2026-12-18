from typing import Any
from fastapi.responses import JSONResponse

from app.shared.schemas import APIResponse


def success(message: str, data: Any = None) -> APIResponse:
    return APIResponse(status=True, message=message, data=data)


def failure(message: str, status_code: int = 400, data: Any = None) -> APIResponse:
    payload = APIResponse(status=False, message=message, data=data)
    return JSONResponse(
        status_code=status_code,
        content=payload.model_dump(),
    )
